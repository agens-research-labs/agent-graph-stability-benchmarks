#!/usr/bin/env python3
"""Compare benchmark 3 coverage with its saved windows and with all windows set to zero.

Run from the reproduction package with python3 split-variation/window_coverage.py.
Both conditions use the same successful split answers. No model is called.
"""
import csv
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
BENCH = ROOT / "benchmark-3"
EXPECTED = {"gemma4-31b-cloud": (107, 1686, 1584), "haiku-5.5-cloud": (108, 1707, 1593)}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def normalize(text):
    return " " + " ".join(re.findall(r"\w+", text.lower())) + " "


def labelled_values(row, fields_by_label):
    values = defaultdict(set)
    for label in json.loads(row["labels"]):
        field = fields_by_label.get(label["label"])
        value = normalize(label["text"])
        if field and value.strip():
            values[field["id"]].add(value)
    return values


def measure(model, run_dir, repetitions, rows, groups, fields, section_builder, runner, clean):
    folder = run_dir / "benchmark_v4" / "output" / model
    with (folder / "processed.csv").open(newline="", encoding="utf-8") as file:
        processed = list(csv.DictReader(file))
    split = defaultdict(dict)
    for (doc, rep), record in runner.read_answers(run_dir, model, "split", processed).items():
        split[doc][rep] = record["answers"]["split"]
    bases = defaultdict(set)
    for (doc, _), record in runner.read_answers(run_dir, model, "split_fixed", processed).items():
        bases[doc].add(record["base_rep"])

    saved_windows = run_dir / "kept" / "benchmark-v4" / "windows" / f"{model}.json"
    windows = json.loads(saved_windows.read_text(encoding="utf-8"))["windows"]
    window_options = ({field: 0 for field in windows}, windows)
    inputs = {group: (group, "identity") if group in ("people", "finances") else (group,) for group in groups}
    fields_by_label = {field["label"]: field for field in fields}
    counts = {group: Counter() for group in groups}
    lengths = {group: ([], []) for group in groups}
    documents = 0
    reference_covered = 0

    for doc, answers in split.items():
        if len(answers) != repetitions:
            continue
        documents += 1
        lines = [line for line in clean(rows[doc]["text"]).splitlines() if line.strip()]
        values = labelled_values(rows[doc], fields_by_label)
        coverage = {field["id"]: [0, 0] for field in fields if field["id"] in values}
        (reference_rep,) = bases[doc]
        for rep, saved in sorted(answers.items()):
            reconstructed = [section_builder(saved["numbers"], lines, groups, widths) for widths in window_options]
            assert reconstructed[1] == {group: saved[group] or "" for group in groups}, (model, doc, rep)
            for group, sections in inputs.items():
                contexts = ["\n".join(text[key] for key in sections) for text in reconstructed]
                for lengths_by_condition, text in zip(lengths[group], reconstructed):
                    lengths_by_condition.append(sum(len(text[key].splitlines()) for key in sections))
                normalized = [normalize(context) for context in contexts]
                for field in groups[group]:
                    field_id = field["id"]
                    if field_id not in coverage:
                        continue
                    match = all if field["type"] == "list" else any
                    without, with_windows = [match(value in text for value in values[field_id]) for text in normalized]
                    counts[group]["gained"] += with_windows and not without
                    counts[group]["lost"] += without and not with_windows
                    coverage[field_id][0] += without
                    coverage[field_id][1] += with_windows
                    reference_covered += rep == reference_rep and with_windows
        for field in fields:
            field_id = field["id"]
            if field_id not in coverage:
                continue
            without, with_windows = coverage[field_id]
            count = counts[field["group"]]
            count["pairs"] += 1
            count["without"] += without
            count["with"] += with_windows
            count["always_without"] += without == repetitions
            count["always_with"] += with_windows == repetitions

    total = sum(counts.values(), Counter())
    assert (documents, total["pairs"], reference_covered) == EXPECTED[model]
    print(f"\n{model} | {documents} complete documents | {repetitions} repetitions per document")
    print(f"Checks: all saved sections reconstructed exactly; {reference_covered} covered pairs "
          "at the split_fixed reference, matching benchmark-3/empties_fixed_out.txt.")
    print("Group | labelled pairs | covered occurrences without / with windows | gained / lost occurrences "
          "| pairs covered in all repetitions without / with windows | median lines without / with windows")
    for group, count in [("All", total), *counts.items()]:
        occurrences = repetitions * count["pairs"]
        without, with_windows = count["without"], count["with"]
        assert with_windows - without == count["gained"] - count["lost"]
        rates = f"{without} ({without / occurrences:.3%}) / {with_windows} ({with_windows / occurrences:.3%})"
        line_counts = " / ".join(f"{median(items):g}" for items in lengths[group]) if group != "All" else "—"
        print(f"{group} | {count['pairs']} | {rates} | {count['gained']} / {count['lost']} | "
              f"{count['always_without']} / {count['always_with']} | {line_counts}")


def main():
    v4 = load("window_coverage_v4", BENCH / "run_v4.py")
    rebuild = load("window_coverage_rebuild", BENCH / "utilities" / "rebuild_windows.py")
    clean = load("window_coverage_clean", ROOT / "benchmark-1-2" / "utilities" / "clean.py").clean
    cfg = v4.load_config()
    _, fields = v4.load_fields()
    groups = {group: [field for field in fields if field["group"] == group]
              for group in dict.fromkeys(field["group"] for field in fields)}
    short_fields = [field for field in fields if field["type"] != "long_text"]
    v4.run.load_samples(cfg)  # checks the dataset checksum and document IDs
    with (BENCH / cfg["dataset"]["path"]).open(newline="", encoding="utf-8") as file:
        rows = {Path(row["document_path"]).stem: row for row in csv.DictReader(file)}
    run_dir = BENCH / "results" / "run_2026-12-01_12-17-56"
    print("Benchmark 3: coverage on the test partition with the same split rows, with and without windows.")
    print("Coverage uses the published token-sequence criterion. An occurrence is a document × short field × repetition.")
    print("Line counts include the identity section for people and finances and omit section headers.")
    for model in EXPECTED:
        measure(model, run_dir, cfg["repetitions"], rows, groups, short_fields, rebuild.sections, v4.run, clean)


if __name__ == "__main__":
    main()

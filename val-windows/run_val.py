#!/usr/bin/env python3
"""Windows of benchmark 3 on the validation partition (10 December 2026).

On the test partition, adding the windows of benchmark 3 to the lines split gives raises the coverage of the labelled
values from 85.961% to 93.950% with gemma and from 86.462% to 92.970% with Haiku (split-variation/window_coverage.py of
the reproduction package). The windows were chosen on the test partition (context-test). This script asks how much of
that gain is found on the 108 reports of val.csv, which were not used to choose them.

    python3 run_val.py --check          # no model: graphs, paths of the utilities, val.csv, counts
    python3 run_val.py                  # both models, or resumes them where they stopped
    python3 run_val.py --model gemma4-31b-cloud
    python3 run_val.py --report-only    # no model: the control on the test partition, then out.txt

The node split is that of benchmark 3, unchanged: the same prompt, schema, model settings, input utilities (clean and
number) and output utility (rebuild_windows.py with the windows of the model). It is taken from the graph kept with the
run of 1 December 2026, and a-graph runs in the kept folder, so the kept utilities and windows are used. Every answer is
saved with the line numbers of split and the sections rebuilt with the windows; the count rebuilds the sections again
with the windows and with every window at 0 (only the lines split gives).

Ctrl+C once: no new run starts; twice: the runs in progress are stopped. A run again resumes.
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import os
import random
import re
import signal
import subprocess
import sys
import threading
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from statistics import median

import yaml

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RUN3 = ROOT / "benchmark-3" / "results" / "run_2026-12-01_12-17-56"     # benchmark 3 (paper name)
KEPT = RUN3 / "kept" / "benchmark-v4"                                   # the cwd of a-graph
VAL = ROOT / "rules-unseen" / "data" / "val.csv"
VAL_MD5 = "25bd41cb33da365bf369541365c1206a"
MODELS = ("gemma4-31b-cloud", "haiku-5.5-cloud")
SEED = 20261210
UTILITIES = ("clean", "number", "rebuild")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = load("run", ROOT / "benchmark-1-2" / "run.py")
rebuild = load("rebuild_windows", KEPT / "utilities" / "rebuild_windows.py")
clean = load("clean_kept", KEPT.parent / "realkie-containment" / "utilities" / "clean.py").clean
GROUPS = yaml.safe_load((KEPT.parent / "realkie-containment" / "fields.yml").read_text(encoding="utf-8"))["groups"]
FIELDS = [{**f, "group": g} for g, items in GROUPS.items() for f in items]
SHORT = [f for f in FIELDS if f["type"] != "long_text"]
KEYS = [f["id"] for f in FIELDS]
INPUTS = {g: (g, "identity") if g in run.GROUPS_WITH_IDENTITY else (g,) for g in GROUPS}

# The table of split-variation/window_coverage_out.txt (reproduction package, 10 December 2026): the count below must
# give it again from the answers of benchmark 3 before it counts the answers on val.csv.
TEST_TABLE = {
    "gemma4-31b-cloud": """\
All | 1686 | 14493 (85.961%) / 15840 (93.950%) | 1347 / 0 | 1418 / 1567 | —
identity | 378 | 3662 (96.878%) / 3685 (97.487%) | 23 / 0 | 364 / 367 | 4 / 5
addresses | 502 | 4086 (81.394%) / 4888 (97.371%) | 802 / 0 | 397 / 488 | 6 / 24
people | 404 | 3095 (76.609%) / 3374 (83.515%) | 279 / 0 | 299 / 328 | 16 / 49
finances | 382 | 3528 (92.356%) / 3771 (98.717%) | 243 / 0 | 349 / 375 | 9 / 47
texts | 20 | 122 (61.000%) / 122 (61.000%) | 0 / 0 | 9 / 9 | 15 / 15""",
    "haiku-5.5-cloud": """\
All | 1707 | 14759 (86.462%) / 15870 (92.970%) | 1111 / 0 | 1366 / 1527 | —
identity | 382 | 3638 (95.236%) / 3641 (95.314%) | 3 / 0 | 347 / 349 | 5 / 5
addresses | 508 | 4286 (84.370%) / 5027 (98.957%) | 741 / 0 | 387 / 497 | 6 / 30
people | 409 | 3114 (76.137%) / 3312 (80.978%) | 198 / 0 | 281 / 302 | 20 / 37
finances | 388 | 3607 (92.964%) / 3774 (97.268%) | 167 / 0 | 344 / 372 | 14 / 42
texts | 20 | 114 (57.000%) / 116 (58.000%) | 2 / 0 | 7 / 7 | 26 / 27""",
}


# ---------------------------------------------------------------- data

def rows_of(path):
    with open(path, newline="", encoding="utf-8") as f:
        return {Path(r["document_path"]).stem: r for r in csv.DictReader(f)}


def lines_of(text):
    """The lines of the report as number_lines.py numbers them: cleaned, the empty ones left out."""
    return [line for line in clean(text).splitlines() if line.strip()]


def windows_of(model):
    return json.loads((KEPT / "windows" / f"{model}.json").read_text(encoding="utf-8"))["windows"]


def val_rows():
    if hashlib.md5(VAL.read_bytes()).hexdigest() != VAL_MD5:
        sys.exit(f"{VAL}: md5 differs from {VAL_MD5}")
    return rows_of(VAL)


# ---------------------------------------------------------------- graph

def graph_of(model):
    """The graph of benchmark 3 reduced to its node split, with the utilities that node uses."""
    kept = yaml.safe_load((KEPT / "graphs" / model / "split.yml").read_text(encoding="utf-8"))
    node = next(n for n in kept["graph"]["nodes"] if n["id"] == "split")
    g = dict(kept)
    g["passport"] = {"adl": {**kept["passport"]["adl"], "name": "realkie-split-val",
                             "description": "The node split of benchmark 3 alone, with its input and output utilities"}}
    g["utilities"] = [u for u in kept["utilities"] if u["id"] in UTILITIES]
    g["resources"] = {**kept["resources"],
                      "prompts": [p for p in kept["resources"]["prompts"] if p["id"] == node["resources"]["prompt"]]}
    g["graph"] = {"nodes": [node], "edges": [{"start": "split"}]}
    return g, kept, node


def write_graph(model):
    """Writes the graph, then checks it: the node, its prompt, the models and the utilities read back from the file are
    those of the kept graph; every file the utilities name exists in the kept folder; a-graph --check passes."""
    g, kept, node = graph_of(model)
    path = HERE / "graphs" / model / "split.yml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.dump(g, Dumper=run._Dumper, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")
    back = yaml.safe_load(path.read_text(encoding="utf-8"))
    problems = []
    if back["graph"]["nodes"] != [node]:
        problems.append("the node split differs from the kept graph")
    if back["resources"]["prompts"] != [p for p in kept["resources"]["prompts"] if p["id"] == node["resources"]["prompt"]]:
        problems.append("the prompt of split differs from the kept graph")
    if back["models"] != kept["models"]:
        problems.append("the models differ from the kept graph")
    used = [node["message"]["input"]["utility"], node["message"]["output"]["utility"]]
    if [u for u in (used[0] + [used[1]])] != ["clean", "number", "rebuild"]:
        problems.append(f"split uses the utilities {used}")
    for u in back["utilities"]:
        if u not in kept["utilities"]:
            problems.append(f"the utility {u['id']} differs from the kept graph")
        for a in u.get("args", []):
            if a.endswith((".py", ".json", ".yml")) and not (KEPT / a).is_file():
                problems.append(f"the utility {u['id']}: {a} does not exist in {KEPT}")
    env = {**os.environ, "ANTHROPIC_API_KEY": os.environ.get("ANTHROPIC_API_KEY") or "placeholder-for-check"}
    chk = subprocess.run([run.A_GRAPH, "--check", str(path)], capture_output=True, text=True, cwd=KEPT, env=env)
    if chk.returncode != 0:
        problems.append(f"a-graph --check: {chk.stdout}{chk.stderr}")
    if problems:
        sys.exit(f"{path}:\n  " + "\n  ".join(problems))
    return path


# ---------------------------------------------------------------- runs

FATAL = threading.Event()
WRITE = threading.Lock()
IN_A_ROW = [0]            # answers 400 in a row, on any run (run.py: FATAL_400)
CREDIT = re.compile(r"credit balance|billing|payment|insufficient (credit|funds|balance)", re.I)


def repair(path):
    """Takes away a last line left incomplete by a stop while it was written (context-test/test_context.py)."""
    if not path.exists():
        return 0
    data = path.read_bytes()
    if not data or data.endswith(b"\n"):
        return 0
    keep = data[:data.rfind(b"\n") + 1]
    path.write_bytes(keep)
    return len(data) - len(keep)


def done_of(path):
    out = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            out[(r["sample"], r["rep"])] = r["split"]
    return out


def check_split(answer, lines, windows):
    """None when the answer is valid; otherwise (kind, error). The sections must be those rebuilt from the numbers with
    the lines of this report: another text means the file of the session was mixed up, and everything stops."""
    if not isinstance(answer, dict):
        return "model", "split: the answer is not a JSON object"
    numbers = answer.get("numbers")
    if not (isinstance(numbers, dict) and set(numbers) == set(KEYS) and all(
            isinstance(v, list) and all(isinstance(n, int) and not isinstance(n, bool) for n in v)
            for v in numbers.values())):
        return "model", f"split: the numbers of the {len(KEYS)} fields are missing"
    if any(not isinstance(answer.get(g), str) for g in GROUPS):
        return "model", "split: a section is missing"
    if rebuild.sections(numbers, lines, GROUPS, windows) != {g: answer[g] for g in GROUPS}:
        return "fatal", "split: the sections are not those of the numbers on this report (file of the session mixed up)"
    return None


class Progress:
    def __init__(self, model, total, todo):
        self.model, self.total, self.todo = model, total, todo
        self.done = total - todo
        self.ok = self.failed = 0
        self.t0 = time.time()
        self.lock = threading.Lock()

    def step(self, ok):
        with self.lock:
            if ok:
                self.ok += 1
                self.done += 1
            else:
                self.failed += 1
            secs = time.time() - self.t0
            left = self.total - self.done
            eta = f"{left * secs / self.ok / 60:.0f} min" if self.ok else "-"
            return f"[{self.model}] {self.done}/{self.total} answers, {left} left, about {eta}; failed attempts {self.failed}"


def one(model, gpath, sample, rep, cfg, outdir, windows, progress):
    lines = lines_of(sample["text"])
    attempts = services = 0
    while not run.STOP.is_set() and not FATAL.is_set():
        answers, err, log, secs = run.execute(gpath, sample["text"], cfg.get("timeout", 1800))
        kind = None
        if err is None:
            a = (answers or {}).get("split")
            if isinstance(a, str):
                try:
                    a = json.loads(a)
                except json.JSONDecodeError:
                    pass
            bad = check_split(a, lines, windows)
            if bad:
                kind, err = bad
        with WRITE:
            with open(outdir / "split.log", "a", encoding="utf-8") as f:
                f.write(f"=== {sample['id']} rep {rep} {secs:.0f}s {err or 'ok'}\n{log}\n")
            if err is None:
                with open(outdir / "answers.jsonl", "a", encoding="utf-8") as f:
                    f.write(json.dumps({"sample": sample["id"], "rep": rep, "seconds": round(secs), "split": a},
                                       ensure_ascii=False) + "\n")
        if err is None:
            with WRITE:
                IN_A_ROW[0] = 0
            print(f"{progress.step(True)} | {sample['id'][:8]} rep {rep} ok in {secs:.0f}s", flush=True)
            return
        kind = kind or run.kind_of(err)
        # added 10 December 2026, after the credit of Anthropic ran out during the first launch: the message about the
        # credit is in the JSON lines of the log, which run.kind_of does not read; and many 400 in a row stop
        # everything, as in run.py
        with WRITE:
            IN_A_ROW[0] = IN_A_ROW[0] + 1 if run.is_400(err) else 0
            if (run.is_400(err) and CREDIT.search(log or "")) or IN_A_ROW[0] >= run.FATAL_400:
                kind = "fatal"
        with WRITE:
            with open(outdir / "fails.csv", "a", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow([sample["id"], rep, kind, round(secs), err[:300]])
        print(f"{progress.step(False)} | {sample['id'][:8]} rep {rep}: {kind}: {err[:200]}", flush=True)
        if kind == "interrupted":
            return
        if kind == "fatal":
            FATAL.set()
            return
        if kind == "service":
            services += 1
            if services > run.SERVICE_RETRIES:
                return
            for _ in range(run.SERVICE_PAUSE):
                if run.STOP.is_set():
                    return
                time.sleep(1)
        else:
            attempts += 1
            if attempts >= cfg.get("attempts", 3):
                return


def execute(models, cfg, rows):
    reps = cfg["repetitions"]
    order = sorted(rows)
    random.Random(SEED).shuffle(order)
    run.BASE = KEPT              # a-graph runs in the kept folder of benchmark 3 (run.execute uses BASE as its cwd)
    for model in models:
        outdir = HERE / "results" / model
        outdir.mkdir(parents=True, exist_ok=True)
        cut = repair(outdir / "answers.jsonl")
        if cut:
            print(f"{model}: an incomplete last line was taken away from answers.jsonl ({cut} characters)", flush=True)
        gpath = write_graph(model)
        windows = windows_of(model)
        done = done_of(outdir / "answers.jsonl")
        todo = [(s, r) for r in range(reps) for s in order if (s, r) not in done]
        progress = Progress(model, len(rows) * reps, len(todo))
        print(f"== {model}: {len(todo)} runs to do of {len(rows) * reps}", flush=True)
        samples = {s: {"id": s, "text": rows[s]["text"]} for s in rows}
        with ThreadPoolExecutor(cfg.get("parallel", 4)) as ex:
            for f in as_completed([ex.submit(one, model, gpath, samples[s], r, cfg, outdir, windows, progress)
                                   for s, r in todo]):
                f.result()
        if run.STOP.is_set() or FATAL.is_set():
            print("stopped: a fatal error, see fails.csv" if FATAL.is_set() else "stopped: run it again to resume",
                  flush=True)
            return False
    return True


# ---------------------------------------------------------------- count

def normalize(text):
    return " " + " ".join(re.findall(r"\w+", text.lower())) + " "


def labelled_values(row):
    by_label = {f["label"]: f for f in SHORT}
    values = defaultdict(set)
    for label in json.loads(row["labels"]):
        field = by_label.get(label["label"])
        value = normalize(label["text"])
        if field and value.strip():
            values[field["id"]].add(value)
    return values


def benchmark3_answers(model):
    """The answers of split in benchmark 3: for every repetition in processed.csv, the last line of split.jsonl
    (run.read_answers)."""
    folder = RUN3 / "benchmark_v4" / "output" / model
    with (folder / "processed.csv").open(newline="", encoding="utf-8") as f:
        keys = {(r["sample"], int(r["rep"])) for r in csv.DictReader(f) if r["config"] == "split"}
    out = defaultdict(dict)
    for line in (folder / "split.jsonl").read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue
        if (r["sample"], r["rep"]) in keys:
            out[r["sample"]][r["rep"]] = r["answers"]["split"]
    return out


def measure(answers, rows, windows, reps):
    """The coverage of the short fields with the windows at 0 and with the windows of the model, on the reports with all
    the repetitions (split-variation/window_coverage.py, with a count per field added)."""
    options = ({f: 0 for f in windows}, windows)
    counts = {g: Counter() for g in GROUPS}
    per_field = {f["id"]: Counter() for f in SHORT}
    lengths = {g: ([], []) for g in GROUPS}
    documents = 0
    for doc, saved_reps in answers.items():
        if len(saved_reps) != reps:
            continue
        documents += 1
        lines = lines_of(rows[doc]["text"])
        values = labelled_values(rows[doc])
        coverage = {f["id"]: [0, 0] for f in SHORT if f["id"] in values}
        for rep, saved in sorted(saved_reps.items()):
            texts = [rebuild.sections(saved["numbers"], lines, GROUPS, widths) for widths in options]
            assert texts[1] == {g: saved[g] or "" for g in GROUPS}, ("sections not rebuilt", doc, rep)
            for g, keys in INPUTS.items():
                for count, text in zip(lengths[g], texts):
                    count.append(sum(len(text[k].splitlines()) for k in keys))
                normalized = [normalize("\n".join(text[k] for k in keys)) for text in texts]
                for f in (f for f in SHORT if f["group"] == g and f["id"] in coverage):
                    match = all if f["type"] == "list" else any
                    without, with_windows = [match(v in t for v in values[f["id"]]) for t in normalized]
                    counts[g]["gained"] += with_windows and not without
                    counts[g]["lost"] += without and not with_windows
                    coverage[f["id"]][0] += without
                    coverage[f["id"]][1] += with_windows
        for f in SHORT:
            if f["id"] not in coverage:
                continue
            without, with_windows = coverage[f["id"]]
            for c in (counts[f["group"]], per_field[f["id"]]):
                c["pairs"] += 1
                c["without"] += without
                c["with"] += with_windows
                c["always_without"] += without == reps
                c["always_with"] += with_windows == reps
    return documents, counts, per_field, lengths


def table(counts, lengths, reps):
    total = sum(counts.values(), Counter())
    out = []
    for g, c in [("All", total), *counts.items()]:
        occurrences = reps * c["pairs"]
        assert c["with"] - c["without"] == c["gained"] - c["lost"]
        rates = (f"{c['without']} ({c['without'] / occurrences:.3%}) / {c['with']} ({c['with'] / occurrences:.3%})"
                 if occurrences else "- / -")
        median_lines = " / ".join(f"{median(x):g}" if x else "-" for x in lengths[g]) if g != "All" else "—"
        out.append(f"{g} | {c['pairs']} | {rates} | {c['gained']} / {c['lost']} | "
                   f"{c['always_without']} / {c['always_with']} | {median_lines}")
    return out, total


HEAD = ("Group | labelled pairs | covered occurrences without / with windows | gained / lost occurrences "
        "| pairs covered in all repetitions without / with windows | median lines without / with windows")


def report(cfg):
    reps = cfg["repetitions"]
    test = rows_of(ROOT / "benchmark-1-2" / cfg["dataset"]["path"])
    if hashlib.md5((ROOT / "benchmark-1-2" / cfg["dataset"]["path"]).read_bytes()).hexdigest() != cfg["dataset"]["md5"]:
        sys.exit("test.csv: md5 differs from benchmark_config.yml")
    val = val_rows()
    L = ["Windows of benchmark 3 on the validation partition (val-windows/run_val.py).",
         "Coverage of the 26 short fields with the token-sequence criterion of split-variation/window_coverage.py: a "
         "single-value field is covered when one of its labelled values is in the text the agent receives, a list "
         "field when all are. An occurrence is a report x labelled field x repetition. People and finances receive the "
         "identity section too. Without windows: every window at 0 (only the lines split gives). With windows: the "
         "windows of benchmark 3 for the model, unchanged. Both come from the same answer of split.",
         "Line counts are per agent and omit section headers.", ""]
    for model in MODELS:
        windows = windows_of(model)
        # control: the count gives again the table of window_coverage_out.txt on the answers of benchmark 3
        _, counts, _, lengths = measure(benchmark3_answers(model), test, windows, reps)
        lines, test_total = table(counts, lengths, reps)
        if "\n".join(lines) != TEST_TABLE[model]:
            sys.exit(f"{model}: the count on the test partition differs from window_coverage_out.txt:\n"
                     + "\n".join(lines))
        out = HERE / "results" / model
        if not (out / "answers.jsonl").exists():
            L.append(f"## {model}\n\nNo answers on val.csv yet.\n")
            continue
        answers = defaultdict(dict)
        for (s, r), a in done_of(out / "answers.jsonl").items():
            answers[s][r] = a
        fails = list(csv.reader(open(out / "fails.csv", encoding="utf-8"))) if (out / "fails.csv").exists() else []
        kinds = Counter(f[2] for f in fails)
        documents, counts, per_field, lengths = measure(answers, val, windows, reps)
        lines, total = table(counts, lengths, reps)
        n = sum(len(v) for v in answers.values())
        never = sorted(s for s in val if s not in answers)
        partial = sorted(s for s in answers if len(answers[s]) != reps)
        occ = reps * total["pairs"]
        L += [f"## {model}", "",
              f"Answers: {n}/{len(val) * reps}. Reports with all {reps} repetitions valid: {documents}/{len(val)}"
              f"{'; with some: ' + ', '.join(s[:8] for s in partial) if partial else ''}"
              f"{'; with none: ' + ', '.join(s[:8] for s in never) if never else ''}. Failed attempts: "
              f"{', '.join(f'{v} {k}' for k, v in sorted(kinds.items())) or '0'}.",
              "Control: the same count on the answers of benchmark 3 gives again, line by line, the table of "
              "window_coverage_out.txt (test partition).", ""]
        if not documents:
            L += ["No report with all the repetitions: nothing to count.", ""]
            continue
        if occ:
            without, with_windows = total["without"] / occ, total["with"] / occ
            t = [x for x in TEST_TABLE[model].splitlines() if x.startswith("All")][0]
            tw, tg = [float(x) for x in re.findall(r"\(([\d.]+)%\)", t)]
            L += [f"Coverage, all labelled pairs: without windows {without:.3%}, with windows {with_windows:.3%}, "
                  f"difference {100 * (with_windows - without):+.1f} points (test partition: {tw:.3f}% / {tg:.3f}%, "
                  f"{tg - tw:+.1f} points).", ""]
        L += [HEAD, *lines, "", "Address fields:", "",
              "Field | window | labelled pairs | covered occurrences without / with windows | pairs covered in all "
              "repetitions without / with windows"]
        for f in (f for f in SHORT if f["group"] == "addresses"):
            c = per_field[f["id"]]
            o = reps * c["pairs"]
            rates = (f"{c['without']} ({c['without'] / o:.1%}) / {c['with']} ({c['with'] / o:.1%})" if o else "- / -")
            L.append(f"{f['id']} | {windows[f['id']]} | {c['pairs']} | {rates} | "
                     f"{c['always_without']} / {c['always_with']}")
        L.append("")
    text = "\n".join(L)
    (HERE / "out.txt").write_text(text, encoding="utf-8")
    print(text)


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="no model: graphs, utilities, val.csv")
    ap.add_argument("--model", nargs="+", choices=MODELS)
    ap.add_argument("--report-only", action="store_true")
    args = ap.parse_args()
    cfg = run.load_config()
    if args.report_only:
        report(cfg)
        return
    val = val_rows()
    test = rows_of(ROOT / "benchmark-1-2" / cfg["dataset"]["path"])
    if len(val) != 108 or set(val) & set(test):
        sys.exit(f"val.csv: {len(val)} reports, {len(set(val) & set(test))} also in test.csv")
    if args.check:
        for model in MODELS:
            print(f"{write_graph(model).relative_to(HERE)}: node, prompt, models and utilities as in the kept graph; "
                  "files of the utilities found; a-graph --check ok")
        pairs = sum(len(labelled_values(r)) for r in val.values())
        print(f"val.csv: {len(val)} reports, md5 ok, none in test.csv; labelled pairs of the 26 short fields: {pairs}; "
              f"runs per model: {len(val) * cfg['repetitions']}; seed {SEED}")
        return
    signal.signal(signal.SIGINT, run.on_interrupt)
    if execute([m for m in MODELS if not args.model or m in args.model], cfg, val):
        report(cfg)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Benchmark v4 on RealKIE, for gemma and Haiku: the graph with split answering line numbers, against the single node.

Question: is a graph where split gives line numbers (instead of copying text) more stable than the single node on the
108 reports, and in which node does the remaining instability arise? Stability, not accuracy; the share of empty
values is the control measure.

Three configurations, for every model, in this order (the single node first and the graph right after, so the two see
the model at the same time):
  single        the single node of benchmark 1 (benchmark-1-2/run.py, unchanged);
  split         the graph split of benchmark 2, changed only in the node split and its utilities: split answers the
                prompt v4 (one list of line numbers for each of the 28 fields, the prompt of split-line-test); its input
                utilities are clean.py and number_lines.py (split-graph-test), which number the lines of the report;
                its output utility, utilities/rebuild_windows.py, gives each agent the lines split names for the fields
                of its group, each with the lines above and below of the window of the field for the model
                (windows/<model>.json, from the minimal context of context-test/report-2.md; 10 lines where the table
                says none; only the lines split gives for the two long texts). The agents, section.py, aggregate.py and
                validate are those of benchmark 2;
  split_fixed   the five agents alone, 10 times, on one answer of split (that of its lowest repetition): with split, it
                separates the instability born in the agents from the instability they receive from split.

The runs, their attempts, the errors of the service and the measures are those of run.py of the benchmark, imported
read-only: this script only points it to this folder, to these three configurations and to these graphs.
benchmark-1-2/ is never written.

    agraph_test /usr/bin/python3 run_v4.py           # runs the benchmark (gemma, then Haiku), or resumes it
    python3 run_v4.py --model gemma4-31b-cloud       # gemma only (Ollama: no key of Anthropic needed)
    python3 run_v4.py --check                        # only writes the graphs and checks them with a-graph --check
    python3 run_v4.py --report-only                  # only writes the report of the runs done so far

Progress: at the start the plan of the runs; while it runs, every 10 seconds a line for the part in progress (runs done
of the part, failed attempts, elapsed time, time left for the part) and every minute a line for the whole benchmark.
Resume: run it again, with the same command. Every finished run is in the files at once, and a run interrupted is done
again; a last line left incomplete by a stop while it was written (power cut, killed process) is taken away first.
Ctrl+C once: no new run starts, the runs in progress end and are recorded; twice: the runs in progress are stopped too.

The state is in progress.json; the results in results/run_<date-time>/:
  benchmark_v4/output/<model>/          the answers (single.jsonl, split.jsonl, split_fixed.jsonl), processed.csv,
                                        fails.csv
  benchmark_v4/observability/<model>/   the log of a-graph of every run
  report/                               <model>.md and metrics.csv
  kept/                                 the code, the configuration, the windows, the graphs and the version of a-graph
                                        of the run: a resume with any of them changed is refused
  run.log                               what run_v4.py printed
"""
import argparse
import csv
import importlib.util
import json
import math
import re
import sys
import threading
import time
from collections import defaultdict
from datetime import datetime
from pathlib import Path

import yaml

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BENCH = ROOT / "benchmark-1-2"
MODELS = ("gemma4-31b-cloud", "haiku-5.5-cloud")
CONTEXT_REPORT = ROOT / "context-test" / "report-2.md"
NONE_WINDOW = 10          # lines above and below for a field whose minimal context is "none": the largest window measured
FIELDS_REL = "../benchmark-1-2/fields.yml"     # paths in the graphs are relative to this folder (cwd of a-graph)
NUMBER_REL = "../split-graph-test/number_lines.py"
REBUILD_REL = "utilities/rebuild_windows.py"
BENCH_NAME = "benchmark_v4"
OVERVIEW_EVERY = 60       # seconds between two lines on the whole benchmark


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = load("run", BENCH / "run.py")
ts = load("test_split", ROOT / "split-prompt-test" / "test_split.py")   # the prompt v4 and the numbering of the lines

# run.py, pointed to this folder and to the configurations of benchmark v4. Its functions read these names when they
# run, so run_model, state_of, read_answers and run_one work here as they work in the benchmark.
run.BASE = HERE
run.PROGRESS = HERE / "progress.json"
run.CONFIGS = ("single", "split", "split_fixed")
run.BENCHMARKS = {BENCH_NAME: run.CONFIGS}
run.BENCH = {c: BENCH_NAME for c in run.CONFIGS}
run.FIXED_BASE = {"split_fixed": "split"}

_execute, _run_one, _kind_of = run.execute, run.run_one, run.kind_of
BROKEN = "are not lines of the report"


def execute(path, text, timeout):
    """run.execute, with the answer of split read as JSON: after its output utility a-graph passes it on as a text."""
    answers, err, log, secs = _execute(path, text, timeout)
    if err is None and isinstance(answers.get("split"), str):
        try:
            answers["split"] = json.loads(answers["split"])
        except json.JSONDecodeError:
            pass
    return answers, err, log, secs


def run_one(model, config, sample, base, partial, timeout, groups, fields):
    """run.run_one, with two more checks on split: the numbers of the 28 fields are in the answer, and every line of the
    sections is a line of this report. A line from another report means the file of the session was mixed up: the
    method is broken and everything stops (kind_of)."""
    answers, err, log, secs = _run_one(model, config, sample, base, partial, timeout, groups, fields)
    if err is None and config == "split":
        nums = answers["split"].get("numbers")
        if not (isinstance(nums, dict) and set(nums) == {f["id"] for f in fields}):
            return None, "split: the numbers of the 28 fields are missing", log, secs
        lines = {" ".join(x.split()) for x in ts.lines_of(sample["text"])}
        bad = [x for gr in groups for x in answers["split"][gr].splitlines() if " ".join(x.split()) not in lines]
        if bad:
            return None, f"split: {len(bad)} lines of the sections {BROKEN}", log, secs
    return answers, err, log, secs


def kind_of(err):
    return "fatal" if BROKEN in err else _kind_of(err)


_say = run.say


def say(text, log):
    """run.say, without the line of progress of a part after a Ctrl+C: there run.py counts the runs that never started
    as done, and the line would read as the part finished. The line OVERALL at the end gives what was done."""
    if run.STOP.is_set() and re.search(r"\] \d+/\d+  failed attempts", text):
        return
    _say(text, log)


run.execute, run.run_one, run.kind_of, run.say = execute, run_one, kind_of, say


# ---------------------------------------------------------------- configuration, fields, windows


def load_config():
    """benchmark_config.yml of the benchmark, read-only: the same settings, with the models of benchmark v4 only and the
    path of the CSV relative to this folder."""
    cfg = yaml.safe_load((BENCH / "benchmark_config.yml").read_text(encoding="utf-8"))
    cfg["models"] = [m for m in cfg["models"] if m["name"] in MODELS]
    if [m["name"] for m in cfg["models"]] != list(MODELS):
        sys.exit(f"benchmark_config.yml: the models {list(MODELS)} are not all there")
    cfg["dataset"]["path"] = "../benchmark-1-2/" + cfg["dataset"]["path"]
    return cfg


def load_fields():
    g = yaml.safe_load((BENCH / "fields.yml").read_text(encoding="utf-8"))["groups"]
    return list(g), [{**f, "group": k} for k, items in g.items() for f in items]


def windows_of(model, fields):
    """The window of every field for the model: the minimal context of context-test/report-2.md (lines above and below
    the value), NONE_WINDOW where it is none, 0 for the long texts, which the context test did not measure."""
    text = CONTEXT_REPORT.read_text(encoding="utf-8")
    part = text.split(f"\n## {model}\n")[1].split("\n## ")[0].split("Minimal context (lines above and below the value):")[1]
    table = {}
    for line in part.splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) == 4 and cells[1] not in ("Field", "---", ""):
            table[cells[1]] = cells[2]
    short = [f["id"] for f in fields if f["type"] != "long_text"]
    if sorted(table) != sorted(short):
        sys.exit(f"{CONTEXT_REPORT.name}: the minimal context of {model} does not have the 26 short fields")
    out = {}
    for f in fields:
        if f["type"] == "long_text":
            out[f["id"]] = 0
        elif table[f["id"]] == "none":
            out[f["id"]] = NONE_WINDOW
        elif table[f["id"]].isdigit():
            out[f["id"]] = int(table[f["id"]])
        else:
            sys.exit(f"{CONTEXT_REPORT.name}: minimal context of {f['id']} for {model} is '{table[f['id']]}'")
    return out


def window_path(model):
    return HERE / "windows" / f"{model}.json"


# ---------------------------------------------------------------- graphs


def bench_paths(g):
    """The utilities of the benchmark, written in its graphs relative to its folder, relative to this one."""
    for u in g.get("utilities", []):
        u["args"] = ["../benchmark-1-2/" + a if a.startswith("utilities/") else a for a in u["args"]]
    return g


def graph_split_v4(entry, groups, fields):
    g = bench_paths(run.graph_split(entry, groups, fields))
    g["passport"]["adl"]["name"] = "realkie-split-v4"
    g["passport"]["adl"]["description"] = ("The graph split of benchmark 2, with the node split answering line numbers, "
                                           "turned into the text of each agent with the window of each field")
    g["utilities"] += [
        {"id": "number", "transport": "stdio", "command": "python3", "args": [NUMBER_REL], "timeout": 30},
        {"id": "rebuild", "transport": "stdio", "command": "python3",
         "args": [REBUILD_REL, FIELDS_REL, str(window_path(entry["name"]).relative_to(HERE))], "timeout": 30}]
    prompt = next(p for p in g["resources"]["prompts"] if p["id"] == "p_split")
    prompt["content"]["system"] = ts.SPLIT_V4 + run.descriptions(fields)
    split = next(n for n in g["graph"]["nodes"] if n["id"] == "split")
    keys = [f["id"] for f in fields]
    out = split["message"]["output"]
    out["schema_prompt" if "schema_prompt" in out else "schema"] = {
        "type": "object", "properties": {k: {"type": "array", "items": {"type": "integer"}} for k in keys},
        "required": keys, "additionalProperties": False}
    out["utility"] = "rebuild"
    split["message"]["input"]["utility"] = ["clean", "number"]
    return g


def same_as_before(model, g):
    """The checks that the graph is what was decided: the node split, its prompt and its model the same as in
    split-line-test; the agents, validate, their prompts and utilities the same as in the graph split of benchmark 2.
    Returns the differences."""
    diffs = []
    nodes = {n["id"]: n for n in g["graph"]["nodes"]}
    prompts = {p["id"]: p for p in g["resources"]["prompts"]}
    utils = {u["id"]: u for u in g["utilities"]}
    line = yaml.safe_load((ROOT / "split-line-test" / "graphs" / "main" / model / "split.yml").read_text(encoding="utf-8"))
    ln = line["graph"]["nodes"][0]
    if line["resources"]["prompts"][0]["content"] != prompts["p_split"]["content"]:
        diffs.append("the prompt of split differs from split-line-test")
    if ln["model"] != nodes["split"]["model"] or line["models"] != g["models"]:
        diffs.append("the model of split differs from split-line-test")
    key = "schema_prompt" if "schema_prompt" in ln["message"]["output"] else "schema"
    if ln["message"]["output"].get(key) != nodes["split"]["message"]["output"].get(key):
        diffs.append("the schema of split differs from split-line-test")
    b2 = bench_paths(yaml.safe_load((BENCH / "graphs" / model / "split.yml").read_text(encoding="utf-8")))
    b2_nodes = {n["id"]: n for n in b2["graph"]["nodes"]}
    b2_prompts = {p["id"]: p for p in b2["resources"]["prompts"]}
    b2_utils = {u["id"]: u for u in b2["utilities"]}
    for nid in b2_nodes:
        if nid != "split" and b2_nodes[nid] != nodes.get(nid):
            diffs.append(f"the node {nid} differs from benchmark 2")
    for pid in b2_prompts:
        if pid != "p_split" and b2_prompts[pid] != prompts.get(pid):
            diffs.append(f"the prompt {pid} differs from benchmark 2")
    for uid in b2_utils:
        if b2_utils[uid] != utils.get(uid):
            diffs.append(f"the utility {uid} differs from benchmark 2")
    if b2["graph"]["edges"] != g["graph"]["edges"] or b2["models"] != g["models"]:
        diffs.append("the edges or the model differ from benchmark 2")
    return diffs


def write_graphs(cfg, groups, fields):
    """Writes the windows and the graphs of every model, checks them against the earlier tests and with a-graph --check."""
    paths, diffs = [], []
    for entry in cfg["models"]:
        m = entry["name"]
        wp = window_path(m)
        wp.parent.mkdir(parents=True, exist_ok=True)
        wp.write_text(json.dumps({
            "model": m,
            "source": "context-test/report-2.md, minimal context of the model (criterion of recognition version 4)",
            "rule": f"lines above and below every line split gives for the field; none in the table: {NONE_WINDOW}; "
                    "the two long texts: 0 (only the lines split gives)",
            "windows": windows_of(m, fields)}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        split = graph_split_v4(entry, groups, fields)
        diffs += [f"{m}: {d}" for d in same_as_before(m, split)]
        graphs = {"single": bench_paths(run.graph_single(entry, groups, fields)), "split": split,
                  **{f"split_fixed_{gr}": bench_paths(run.graph_split_fixed(entry, groups, fields, gr)) for gr in groups}}
        for name, g in graphs.items():
            if name != "split":   # the single node and the fixed agents: those of the benchmark, as they were run
                before = bench_paths(yaml.safe_load((BENCH / "graphs" / m / f"{name}.yml").read_text(encoding="utf-8")))
                if before != g:
                    diffs.append(f"{m}: {name} differs from the graph of the benchmark")
        for name, g in graphs.items():
            p = run.graph_path(m, name)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("# Written by run_v4.py: change it, not this file.\n"
                         + yaml.dump(g, Dumper=run._Dumper, sort_keys=False, allow_unicode=True, width=120),
                         encoding="utf-8")
            paths.append(p)
    if diffs:
        sys.exit("the graphs are not what was decided:\n  " + "\n  ".join(diffs))
    # a-graph --check needs the variables of the keys to be set, and calls no model: when the key of Anthropic is not
    # there (gemma alone runs without it), the check gets a placeholder
    env = {**run.os.environ, "ANTHROPIC_API_KEY": run.os.environ.get("ANTHROPIC_API_KEY") or "placeholder-for-check"}
    bad = 0
    for p in paths:
        r = run.subprocess.run([run.A_GRAPH, "--check", str(p)], capture_output=True, text=True, cwd=HERE, env=env)
        if r.returncode != 0:
            bad += 1
            print(f"NOT VALID {p.relative_to(HERE)}\n    " + r.stderr.strip().replace("\n", "\n    "), flush=True)
    if bad:
        sys.exit(f"{bad} graphs not valid: nothing was run")
    print(f"graphs written and checked: {len(paths)} (split as in split-line-test, agents as in benchmark 2)", flush=True)


# ---------------------------------------------------------------- kept files, repair, progress


def kept_files():
    return [HERE / "run_v4.py", *sorted((HERE / "utilities").glob("*.py")), *sorted((HERE / "windows").glob("*.json")),
            *sorted((HERE / "graphs").rglob("*.yml")),
            BENCH / "run.py", BENCH / "benchmark_config.yml", BENCH / "fields.yml", *sorted((BENCH / "utilities").glob("*.py")),
            ROOT / "split-graph-test" / "number_lines.py", ROOT / "split-prompt-test" / "test_split.py", CONTEXT_REPORT]


def keep_or_compare(run_dir):
    """At the first start the files of the run are kept in kept/ (paths relative to the parent folder); at every resume
    they are compared with those kept, and a difference stops the script: a run never mixes two versions."""
    kept = run_dir / "kept"
    first = not kept.exists()
    changed = []
    version = run.subprocess.run([run.A_GRAPH, "--version"], capture_output=True, text=True).stdout.strip()
    for p in kept_files():
        k = kept / p.relative_to(ROOT)
        if first:
            k.parent.mkdir(parents=True, exist_ok=True)
            k.write_bytes(p.read_bytes())
        elif not k.exists() or k.read_bytes() != p.read_bytes():
            changed.append(str(p.relative_to(ROOT)))
    vfile = kept / "a-graph-version.txt"
    if first:
        vfile.write_text(version + "\n", encoding="utf-8")
    elif vfile.read_text(encoding="utf-8").strip() != version:
        changed.append(f"a-graph ({vfile.read_text(encoding='utf-8').strip()} -> {version})")
    if changed:
        sys.exit(f"these files differ from those of the run in progress, kept in {kept.relative_to(HERE)}: {changed}. "
                 f"Put them back, or delete progress.json to start a new run.")


def repair(path):
    """Takes away a last line left incomplete by a stop while it was written, so that the file can be read and the run
    is done again. Returns the number of characters taken away."""
    if not path.exists():
        return 0
    data = path.read_bytes()
    if not data or data.endswith(b"\n"):
        return 0
    keep = data[:data.rfind(b"\n") + 1]
    path.write_bytes(keep)
    return len(data) - len(keep)


PART = {"single": "the single node (1 a-graph run per repetition)",
        "split": "the graph with split (split, 5 agents and validate in 1 a-graph run per repetition)",
        "split_fixed": "the 5 agents on a fixed answer of split (5 a-graph runs per repetition)"}


def totals(cfg, samples):
    return len(samples) * cfg["repetitions"]


def overview(cfg, run_dir, samples, groups, names):
    """One line on the whole benchmark, from the files: for every model and configuration the repetitions done of all."""
    parts, done, total = [], 0, 0
    for m in names:
        st, _, _ = run.state_of(m, run_dir, samples, cfg, groups)
        cells = []
        for c in run.CONFIGS:
            d = len(st[c]["done"])
            done += d
            total += totals(cfg, samples)
            cells.append(f"{c} {d}/{totals(cfg, samples)}")
        parts.append(f"{m.split('-')[0]}: " + ", ".join(cells))
    return done, total, " | ".join(parts)


def watcher(cfg, run_dir, samples, groups, names, log, stop, t0):
    while not stop.wait(OVERVIEW_EVERY):
        try:
            done, total, text = overview(cfg, run_dir, samples, groups, names)
        except (ValueError, KeyError, TypeError):
            continue                    # a line of a file being written: the next minute reads it whole
        run.say(f"OVERALL {done}/{total} repetitions ({100 * done / total:.1f}%), elapsed {run.duration(time.time() - t0)}"
                f" | {text}", log)


# ---------------------------------------------------------------- report


def write_report(cfg, pr, run_dir, samples, groups, fields):
    """The metrics of every model, from the answers in output/, with the measures of benchmark 2 (run.py): single
    against split, where the instability is born (split against split_fixed), the stability of split, the empty values
    and the failures. report/<model>.md and report/metrics.csv."""
    short = [f for f in fields if f["type"] != "long_text"]
    long = [f for f in fields if f["type"] == "long_text"]
    R = cfg["repetitions"]
    length = {s["id"]: len(s["text"]) for s in samples}
    csv_rows = []
    out = run_dir / "report"
    out.mkdir(parents=True, exist_ok=True)
    for stp in pr["models"]:
        m = stp["id"]
        st, processed, fails = run.state_of(m, run_dir, samples, cfg, groups)
        ans = defaultdict(dict)
        for config in run.CONFIGS:
            for (x, r), rec in run.read_answers(run_dir, m, config, processed).items():
                ans[(x, config)][r] = rec["answers"]

        def complete_in(*configs):
            return [x["id"] for x in samples if all(len(ans.get((x["id"], c), {})) == R for c in configs)]

        def vals(x, config, f):
            node = "single" if config == "single" else f["group"]
            return [run.value(f, a[node][f["id"]]) for _, a in sorted(ans[(x, config)].items())]

        def raw(x, config, f):
            node = "single" if config == "single" else f["group"]
            return [a[node][f["id"]] for _, a in sorted(ans[(x, config)].items())]

        def compare(label, fn, a, b):
            used = complete_in(a, b)
            xa = [fn(s, a) for s in used]
            xb = [fn(s, b) for s in used]
            d = [p - q for p, q in zip(xa, xb) if not (math.isnan(p) or math.isnan(q))]
            lo, hi = run.bootstrap(d)
            return [label, a, b, len(used), run.mean(xa), run.mean(xb), run.mean(d), lo, hi,
                    sum(v > 1e-12 for v in d), sum(v < -1e-12 for v in d), run.sign_test(d)]

        group_mean = lambda ids: (lambda s, c: run.mean([run.entropy(vals(s, c, f)) for f in ids]))
        rows1 = [compare("Mean entropy of the 26 short fields", group_mean(short), "single", "split"),
                 compare("Joint entropy of the 26 short fields",
                         lambda s, c: run.entropy([tuple(v) for v in zip(*[vals(s, c, f) for f in short])]),
                         "single", "split")]
        for gr in groups:
            ids = [f for f in short if f["group"] == gr]
            rows1.append(compare(f"Group {gr}: mean entropy of its {len(ids)} fields", group_mean(ids), "single", "split"))
        for f in long:
            rows1.append(compare(f"{f['id']}: text dispersion (1 - ROUGE-L)",
                                 lambda s, c, f=f: run.dispersion(raw(s, c, f)), "single", "split"))
        rows2 = [compare(gr, group_mean([f for f in short if f["group"] == gr]), "split", "split_fixed") for gr in groups]
        tables = [("single against split", "Difference = single minus split: positive when split is more stable.",
                   ["Measure", "Samples", "single", "split", "Difference", "95% CI",
                    "Samples more / less stable in split", "p (signs)", "p (Holm)"], rows1),
                  ("Where the instability is born in split",
                   "Mean entropy of the short fields of each agent. Total: the agent in split. Own: the agent alone, on "
                   "a fixed answer of split (split_fixed). Received from split: total minus own.",
                   ["Agent", "Samples", "Total", "Own", "Received from split", "95% CI",
                    "Samples with more / less instability in the whole graph", "p (signs)", "p (Holm)"], rows2)]
        all_rows = rows1 + rows2
        for r, ph in zip(all_rows, run.holm([r[11] for r in all_rows])):
            r.append(ph)
        lines = [f"# Benchmark v4 on RealKIE charities: single node against the graph with split on line numbers. "
                 f"Model {m}\n",
                 f"- Samples: {len(samples)}; repetitions: {R}. Every comparison uses the samples with all the "
                 f"repetitions valid in the configurations it compares; their number is in its table.",
                 "- Entropy in bits with the Miller-Madow correction, mean over the samples. 95% intervals with bootstrap "
                 "over the samples; exact sign test over the samples, and its p-value corrected with the method of Holm "
                 f"over the {len(all_rows)} comparisons of this model.",
                 f"- Windows of the agents: windows/{m}.json.\n"]
        for title, intro, head, rows in tables:
            lines += [f"## {title}\n", intro + "\n", "| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
            for r in rows:
                lines.append(f"| {r[0]} | {r[3]} | {run.f3(r[4])} | {run.f3(r[5])} | {run.f3(r[6])} | "
                             f"[{run.f3(r[7])}, {run.f3(r[8])}] | {r[9]}/{r[10]} | {r[11]:.3g} | {r[12]:.3g} |")
                csv_rows.append([m, title, r[0], r[1], r[2], r[3]] + [run.f3(v) for v in r[4:9]]
                                + [r[9], r[10], f"{r[11]:.3g}", f"{r[12]:.3g}"])
            lines.append("")

        lines.append("## Stability of split\n")
        lines.append("Line numbers: share of the fields whose list of line numbers (as a set) is the same in all the "
                     "repetitions. Sections: the text each agent receives (lines given by split and their windows).\n")
        lines.append("| Section | Samples | Fields with the same line numbers in all the repetitions | Samples with the "
                     "same text in all the repetitions | Lines received, mean |\n|---|---|---|---|---|")
        used = complete_in("split")
        for gr in groups:
            fs = [f["id"] for f in fields if f["group"] == gr]
            same_nums = [len({frozenset(n for n in a["split"]["numbers"].get(f, []) if isinstance(n, int))
                              for _, a in ans[(x, "split")].items()}) == 1 for x in used for f in fs]
            texts = {x: [" ".join((a["split"].get(gr) or "").split()) for _, a in sorted(ans[(x, "split")].items())]
                     for x in used}
            n_lines = [len([y for y in (a["split"].get(gr) or "").splitlines() if y.strip()])
                       for x in used for _, a in ans[(x, "split")].items()]
            lines.append(f"| {gr} | {len(used)} | {100 * sum(same_nums) / max(len(same_nums), 1):.1f}% | "
                         f"{sum(len(set(t)) == 1 for t in texts.values())}/{len(texts)} | "
                         f"{run.f3(run.mean([float(v) for v in n_lines]))} |")
        lines.append("")

        lines.append("## Empty values\n")
        lines.append("A node that always answers empty is stable but does not do its work. Share of the values of the "
                     "short fields of each configuration left empty, over all the repetitions of its complete samples.\n")
        lines.append("| Configuration | Samples | Empty values |\n|---|---|---|")
        for config in run.CONFIGS:
            done = complete_in(config)
            v = [y for x in done for f in short for y in vals(x, config, f)]
            lines.append(f"| {config} | {len(done)} | {100 * sum(y == '' for y in v) / max(len(v), 1):.1f}% |")

        lines.append("\n## Failures\n")
        lines.append("Abandoned: repetitions whose last attempt failed. Left out: samples with an abandoned repetition, "
                     "which can never be complete; their mean length tells whether the long reports are the ones "
                     "missing. Failed attempts: answers of the model not valid. Service: errors of the service, "
                     "retried, which never leave a sample out.\n")
        lines.append(f"Mean length of all the samples: {run.mean(list(map(float, length.values()))):.0f} characters.\n")
        lines.append("| Configuration | Complete samples | Abandoned | Left out | Mean length of the left out | "
                     "Failed attempts | Service errors |\n|---|---|---|---|---|---|---|")
        for config in run.CONFIGS:
            s = st[config]
            lo_len = run.mean([float(length[x]) for x in s["left_out"]]) if s["left_out"] else float("nan")
            fc = [r for r in fails if r["config"] == config]
            lines.append(f"| {config} | {len(complete_in(config))} | {len(s['abandoned'])} | {len(s['left_out'])} | "
                         f"{'n/a' if math.isnan(lo_len) else f'{lo_len:.0f}'} | "
                         f"{sum(r['kind'] == 'model' for r in fc)} | "
                         f"{sum(r['kind'] in ('service', 'outage') for r in fc)} |")
        verdicts = [a["validate"]["valid"] for x in complete_in("split") for _, a in ans[(x, "split")].items()]
        lines.append(f"\n- Records of split judged not valid by its out node: {sum(not v for v in verdicts)} "
                     f"of {len(verdicts)}")
        (out / f"{m}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    with open(out / "metrics.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["model", "table", "measure", "config_a", "config_b", "samples", "mean_a", "mean_b", "difference",
                    "ci_low", "ci_high", "samples_b_more_stable", "samples_b_less_stable", "p_signs", "p_holm"])
        w.writerows(csv_rows)


# ----------------------------------------------------------------


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", choices=MODELS, help="only this model")
    ap.add_argument("--check", action="store_true", help="only writes the graphs and checks them")
    ap.add_argument("--report-only", action="store_true", help="only writes the report of the runs done so far")
    args = ap.parse_args()
    run.lock_folder()
    cfg = load_config()
    groups, fields = load_fields()
    names = [m["name"] for m in cfg["models"]]
    pr = json.loads(run.PROGRESS.read_text(encoding="utf-8")) if run.PROGRESS.exists() else run.new_progress(cfg)
    if [m["id"] for m in pr["models"]] != names:
        sys.exit("the models of progress.json differ from those of benchmark v4: delete progress.json to start a new run")
    samples = run.load_samples(cfg)
    if args.report_only:
        if not pr.get("run"):
            sys.exit("no run in progress: nothing to measure")
        write_report(cfg, pr, HERE / pr["run"], samples, groups, fields)
        print(f"report in {pr['run']}/report", flush=True)
        return
    if args.check:
        if pr.get("run"):
            sys.exit("a run is in progress: its graphs are kept, --check would change them")
        write_graphs(cfg, groups, fields)
        return
    if pr["completed"]:
        print(f"the benchmark is completed: the results are in {pr['run']}. Delete progress.json to start a new run.",
              flush=True)
        return
    write_graphs(cfg, groups, fields)        # before creating anything: graphs not valid leave no trace
    if not pr.get("run"):
        pr["run"] = "results/run_" + datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    run_dir = HERE / pr["run"]
    for d in ("observability", "output"):
        (run_dir / BENCH_NAME / d).mkdir(parents=True, exist_ok=True)
    keep_or_compare(run_dir)
    run.save_progress(pr)
    run.signal.signal(run.signal.SIGINT, run.on_interrupt)
    log = run.Appender(run_dir / "run.log")
    for m in names:
        folder = run_dir / BENCH_NAME / "output" / m
        for p in sorted(folder.glob("*.jsonl")) + sorted(folder.glob("*.csv")):
            cut = repair(p)
            if cut:
                run.say(f"[{m}] {p.name}: an incomplete last line ({cut} characters) taken away; its run is done again",
                        log)
    R, n = cfg["repetitions"], len(samples)
    order = [names.index(args.model)] if args.model else range(len(names))
    run.say(f"run {pr['run']}: {n} reports, {R} repetitions, models {[names[i] for i in order]}", log)
    run.say("plan, for every model in this order:", log)
    for c in run.CONFIGS:
        run.say(f"  {c}: {n * R} repetitions, {PART[c]}", log)
    done, total, text = overview(cfg, run_dir, samples, groups, names)
    run.say(f"already done {done}/{total} repetitions | {text}", log)
    t0, t_before = time.time(), pr["time"]
    stop_watch = threading.Event()
    threading.Thread(target=watcher, args=(cfg, run_dir, samples, groups, names, log, stop_watch, t0),
                     daemon=True).start()
    for mi in order:
        if run.STOP.is_set():
            break
        if not args.model:
            pr["current_model"] = mi
            run.save_progress(pr)
        run.say(f"[{names[mi]}] start", log)
        run.run_model(cfg, pr, mi, run_dir, samples, groups, fields, log)
        pr["time"] = round(t_before + time.time() - t0, 1)
        run.save_progress(pr)
    stop_watch.set()
    left = {m: run.pending(m, run_dir, samples, cfg, groups) for m in names}
    pr["current_model"] = next((i for i, m in enumerate(names) if left[m]), len(names))
    pr["completed"] = all(v == 0 for v in left.values())
    run.save_progress(pr)
    write_report(cfg, pr, run_dir, samples, groups, fields)
    done, total, text = overview(cfg, run_dir, samples, groups, names)
    run.say(f"OVERALL {done}/{total} repetitions | {text}", log)
    if run.STOP.is_set():
        run.say("stopped: run the same command again to resume", log)
    elif pr["completed"]:
        run.say(f"completed: the report is in {pr['run']}/report", log)
    else:
        run.say(f"not completed, runs still to do: {left}. Run the same command again to resume them; the report so far "
                f"is in {pr['run']}/report", log)
    log.close()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Test of the whole graph of benchmark 2 with a prompt of split chosen for each model.

The graph is the graph split of run.py (split, the five agents, validate); only the node split changes, with the
prompt of the tests of split that worked best for the model (PROMPT):
  v4  the prompt v4 of split-prompt-test, one list of line numbers for each of the 28 fields. Its input utilities are
      clean.py and number_lines.py, which numbers the lines and saves them in a file of the run; its output utility is
      rebuild_sections.py, which turns the numbers into the five sections of benchmark 2.
  v6  v4, with rules on how to work (HOW_TO_WORK), tried with gpt-oss on 28 November: in the test v4 its reasoning
      gave up the task in 16 calls out of 21 ("Due to time skip", "Hard. Probably empty"), and the calls that worked
      went through the fields one by one. It made gpt-oss worse (9 runs out of 15, 22 failed attempts), so it is no
      longer used; its results are in results/gpt-oss-20b-cloud-v6.
A model in REASONING runs every node of the graph at that level of reasoning, instead of that of benchmark_config.yml.
gpt-oss runs at medium: at low, the level of the benchmark, it gives up the task of split. Its comparison with the
single node then needs the single node at the same level, so the test also runs the single node of benchmark 1 for it,
with the same 5 samples and 3 repetitions, in results/<folder>/single.jsonl.
  v1  the prompt v1 of split-prompt-test, which copies the lines in five sections; the node is that of benchmark 2
      with this prompt, and nothing else changes.
The agents, section.py, aggregate.py and validate are those of benchmark 2. The benchmark folder is not changed: run.py,
its configuration and test_split.py are only read.

    agraph_test /usr/bin/python3 test_split_graph.py        # runs the test, or resumes it where it stopped
    python3 test_split_graph.py --model gemma4-31b-cloud    # one model only (Ollama: no key of Anthropic needed)
    python3 test_split_graph.py --report-only               # only writes report.md

The same 5 samples and 3 repetitions as the tests of split. The answers of every node are in
results/<folder>/answers.jsonl, the logs in graph.log, the failures in fails.csv; the graphs in
graphs/<folder>/split.yml; the report in report.md. <folder> is the name of the model, followed by the prompt when it
is not v4 (gemma4-31b-cloud-v1, gpt-oss-20b-cloud-v6). results/gemma4-31b-cloud and results/gpt-oss-20b-cloud hold the
first runs of gemma and gpt-oss with v4, not used in the report. Ctrl+C once: no new run starts; twice: the runs in progress
are stopped.

The report compares, on the samples complete in all the sources of a model:
  single        the first 3 repetitions of the single node of benchmark 1 (one agent for the 28 fields);
  benchmark 2   the first 3 repetitions of the graph split of benchmark 2 (old prompt of split);
  test          the node split alone in split-prompt-test, with the same prompt (only for the measures of split);
  graph         this test.
"""
import argparse
import csv
import importlib.util
import json
import signal
import statistics as st
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import yaml

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
BENCH = HERE.parent / "benchmark-1-2"
SPLIT_TEST = HERE.parent / "split-prompt-test"
PROMPT = {"gpt-oss-20b-cloud": "v4", "gemma4-31b-cloud": "v1", "haiku-5.5-cloud": "v4"}
REASONING = {"gpt-oss-20b-cloud": "medium"}   # a level of reasoning other than that of benchmark_config.yml
NUMBERS = ("v4", "v6")                  # the prompts that answer line numbers
MODELS = tuple(PROMPT)
SAMPLES = ("fec63cd078fc07f0f6dca3874479ea86", "0e1d0f6884f32475be10cb63a27478be", "3e85c3e819e3b61d0ae04873ee99180f",
           "7232233bcc5b15303d6fe00eba0278b4", "5adcca9bdaa59347247cab8146a89b01")   # those of the tests of split
REPS = 3
SERVICE_RETRIES = 10
SERVICE_PAUSE = 30
FOLDER = Path(tempfile.gettempdir()) / "a-graph-doc"   # where number_lines.py saves the lines of a run
HERE_REL = Path("..") / HERE.name                       # the paths of the utilities are relative to the folder of run.py


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = load("run", BENCH / "run.py")
ts = load("test_split", SPLIT_TEST / "test_split.py")


HOW_TO_WORK = (
    "How to work:\n"
    "- Go through the 28 fields one by one, in the order of the list below. For each field, find its value in the "
    "report and give the numbers of its lines.\n"
    "- Do not stop before the last field, and do not skip a field because the report is long: the value of most fields "
    "is in one or two lines.\n"
    "- Give an empty list only for a field whose value is not in the report.\n\n"
)


def tag(name):
    """The folder of the results and of the graph of a model: its name, followed by the prompt when it is not v4 and by
    the level of reasoning when it is not that of the benchmark."""
    return name + ("" if PROMPT[name] == "v4" else f"-{PROMPT[name]}") + (f"-{REASONING[name]}" if name in REASONING else "")


def entry_of(entry):
    """The entry of the model in benchmark_config.yml, with the level of reasoning of REASONING."""
    if entry["name"] not in REASONING:
        return entry
    return {**entry, "node": {**entry["node"], "reasoning": REASONING[entry["name"]]}}


def graph(entry, groups, fields, version):
    g = run.graph_split(entry, groups, fields)
    g["passport"]["adl"]["name"] = f"realkie-split-{version}"
    prompt = next(p for p in g["resources"]["prompts"] if p["id"] == "p_split")
    if version == "v1":
        g["passport"]["adl"]["description"] = "The graph split of benchmark 2, with the prompt v1 of split"
        prompt["content"]["system"] = ts.SPLIT3
        return g
    g["passport"]["adl"]["description"] = ("The graph split of benchmark 2, with the node split answering line numbers, "
                                           "turned into text by its output utility")
    g["utilities"] += [
        {"id": "number", "transport": "stdio", "command": "python3", "args": [str(HERE_REL / "number_lines.py")],
         "timeout": 30},
        {"id": "rebuild", "transport": "stdio", "command": "python3",
         "args": [str(HERE_REL / "rebuild_sections.py"), "fields.yml"], "timeout": 30}]
    assert ts.SPLIT_V4.endswith("Fields:\n")
    system = ts.SPLIT_V4 if version == "v4" else ts.SPLIT_V4[:-len("Fields:\n")] + HOW_TO_WORK + "Fields:\n"
    prompt["content"]["system"] = system + run.descriptions(fields)
    split = next(n for n in g["graph"]["nodes"] if n["id"] == "split")
    keys = [f["id"] for f in fields]
    schema = {"type": "object", "properties": {k: {"type": "array", "items": {"type": "integer"}} for k in keys},
              "required": keys, "additionalProperties": False}
    out = split["message"]["output"]
    out["schema_prompt" if "schema_prompt" in out else "schema"] = schema
    out["utility"] = "rebuild"
    split["message"]["input"]["utility"] = ["clean", "number"]
    return g


def done_of(path):
    d = {}
    if path.exists():
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            d[(r["sample"], r["rep"])] = r["answers"]
    return d


FATAL = threading.Event()
WRITE = threading.Lock()


def one(model, version, gpath, sample, rep, groups, fields, cfg, outdir, config="split"):
    """One run of the graph split (config split) or of the single node (config single), with its attempts."""
    lines = {" ".join(x.split()) for x in ts.lines_of(sample["text"])}
    attempts = services = 0
    while not run.STOP.is_set() and not FATAL.is_set():
        answers, err, log, secs = run.execute(gpath, sample["text"], cfg.get("timeout", 1800))
        if err is None:
            if isinstance(answers.get("split"), str):
                try:
                    answers["split"] = json.loads(answers["split"])
                except json.JSONDecodeError:
                    pass
            err = run.check_answers(config, answers, groups, fields)
        if err is None and config == "split" and version in NUMBERS:
            nums = answers["split"].get("numbers")
            if not (isinstance(nums, dict) and set(nums) == {f["id"] for f in fields}):
                err = "split: the numbers of the 28 fields are missing"
            else:
                bad = [x for gr in groups for x in answers["split"][gr].splitlines() if " ".join(x.split()) not in lines]
                if bad:
                    err = f"split: {len(bad)} lines of the sections are not lines of the report"   # the method is broken
        with WRITE:
            with open(outdir / f"{'graph' if config == 'split' else 'single'}.log", "a", encoding="utf-8") as f:
                f.write(f"=== {sample['id']} rep {rep} {secs:.0f}s {err or 'ok'}\n{log}\n")
        if err is None:
            with WRITE:
                with open(outdir / ("answers.jsonl" if config == "split" else "single.jsonl"), "a", encoding="utf-8") as f:
                    f.write(json.dumps({"sample": sample["id"], "rep": rep, "seconds": round(secs), "answers": answers},
                                       ensure_ascii=False) + "\n")
            print(f"{model} {config} {sample['id'][:8]} rep {rep}: ok in {secs:.0f}s", flush=True)
            return
        kind = "fatal" if "are not lines of the report" in err else run.kind_of(err)
        with WRITE:
            with open(outdir / "fails.csv", "a", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow([sample["id"], rep, kind, round(secs), err[:300]] + ([] if config == "split" else [config]))
        print(f"{model} {config} {sample['id'][:8]} rep {rep}: {kind}: {err[:200]}", flush=True)
        if kind == "interrupted":
            return
        if kind == "fatal":
            FATAL.set()
            return
        if kind == "service":
            services += 1
            if services > SERVICE_RETRIES:
                return
            time.sleep(SERVICE_PAUSE)
        else:
            attempts += 1
            if attempts >= cfg.get("attempts", 3):
                return


# ---------------------------------------------------------------- report

def first_reps(path, config, model, key):
    """The answers of a configuration of the benchmark of 25 November, first REPS repetitions of every sample."""
    out = ts.OLD_RUN / path / "output" / model
    done = {(r["sample"], r["rep"]) for r in csv.DictReader(open(out / "processed.csv")) if r["config"] == config}
    ans = {}
    for line in open(out / f"{config}.jsonl", encoding="utf-8"):
        r = json.loads(line)
        if r["sample"] in SAMPLES and (r["sample"], str(r["rep"])) in done:
            ans.setdefault(r["sample"], {})[int(r["rep"])] = key(r["answers"])
    return {s: dict(sorted(v.items())[:REPS]) for s, v in ans.items()}


def test_answers(model, version):
    """The answers of the node split alone in split-prompt-test with the same prompt."""
    ans = {}
    path = SPLIT_TEST / "results" / version / model / "answers.jsonl"
    if path.exists():
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            ans.setdefault(r["sample"], {})[r["rep"]] = {"split": r["split"], "numbers": r.get("numbers")}
    return ans


def numbers_by_section(nums, groups, fields):
    return {gr: {n for f in fields if f["group"] == gr for n in nums[f["id"]]} for gr in groups}


def report(names, groups, fields, samples, left_before):
    labels = {}
    with open(BENCH / run.load_config()["dataset"]["path"], newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            labels[Path(r["document_path"]).stem] = json.loads(r["labels"])
    text = {s["id"]: s["text"] for s in samples}
    labs = {gr: {f["label"] for f in fields if f["group"] == gr} for gr in groups}
    short = [f for f in fields if f["type"] != "long_text"]
    longs = [f for f in fields if f["type"] == "long_text"]
    ver = subprocess.run([run.A_GRAPH, "--version"], capture_output=True, text=True).stdout.strip()
    L = ["# Test of the graph split with a prompt of split for each model\n",
         f"a-graph: {ver}. Samples: {', '.join(SAMPLES)}. Repetitions: {REPS}. "
         f"Prompt of split: {', '.join(f'{n} {PROMPT[n]}' for n in names)}.\n",
         "Sources: single = the single node of benchmark 1; benchmark 2 = the graph split of benchmark 2 (old prompt "
         "of split); test = the node split alone in split-prompt-test with the same prompt; graph = this test. First 3 "
         "repetitions of each. Every source of a model is computed on the samples complete in all of them.\n"]
    for name in names:
        version = PROMPT[name]
        new = {}
        for (s, rep), a in done_of(HERE / "results" / tag(name) / "answers.jsonl").items():
            new.setdefault(s, {})[rep] = a
        old = first_reps("benchmark_2", "split", name, lambda a: a)
        if name in REASONING:   # the single node at the same level of reasoning, run by this test
            single = {}
            for (s, rep), a in done_of(HERE / "results" / tag(name) / "single.jsonl").items():
                single.setdefault(s, {})[rep] = {gr: a["single"] for gr in groups}
        else:
            single = first_reps("benchmark_1", "single", name, lambda a: {gr: a["single"] for gr in groups})
        test = test_answers(name, version)
        if name in REASONING:   # benchmark 2 and the test of split ran at another level: only single and graph compare
            old, test = {}, {}
        sources = tuple(src for src in (single, old, test, new) if src)   # a source that does not exist is left out
        full = [s for s in SAMPLES if all(len(src.get(s, {})) == REPS for src in sources)]
        fp = HERE / "results" / tag(name) / "fails.csv"
        fails = [r for r in csv.reader(open(fp)) if len(r) == 5] if fp.exists() else []   # the failures of split
        L.append(f"## {name}, prompt {version}" + (f", reasoning {REASONING[name]}" if name in REASONING else "") + "\n")
        if name in REASONING:
            L.append(f"Every node at reasoning {REASONING[name]}, the single node too (run by this test); benchmark 2 "
                     "and the test of split ran at the level of benchmark_config.yml.\n")
        L.append(f"Runs completed: {sum(len(v) for v in new.values())}/{len(SAMPLES) * REPS}. Failed attempts: "
                 f"{len(fails)}" + (f" ({', '.join(sorted({r[2] for r in fails}))})" if fails else "") +
                 f". Samples complete in all the sources: {len(full)}/{len(SAMPLES)}.\n")
        L.append("### The fields of the record\n")
        L.append("Entropy: mean entropy in bits (Miller-Madow) of the 26 short fields over the 3 repetitions, values "
                 "normalized as in the benchmark (0 = the same value every time). Empty: share of the values left "
                 "empty. Long texts: mean dispersion (1 − ROUGE-L) of the two long texts.\n")
        L.append("| Group | Entropy single | benchmark 2 | graph | Empty single | benchmark 2 | graph |")
        L.append("|---|---|---|---|---|---|---|")
        recs = (("single", single), ("b2", old), ("graph", new))
        for gr in groups + ["all"]:
            cells = {}
            for t, src in recs:
                if not src:
                    cells[t] = ("-", "-")
                    continue
                ent, empty, tot = [], 0, 0
                for s in full:
                    reps = [a for _, a in sorted(src[s].items())]
                    for f in [f for f in short if gr == "all" or f["group"] == gr]:
                        vals = [run.value(f, a[f["group"]][f["id"]]) for a in reps]
                        ent.append(run.entropy(vals))
                        empty += sum(v == "" for v in vals)
                        tot += len(vals)
                cells[t] = (f"{run.mean(ent):.3f}" if ent else "-", f"{100 * empty / tot:.0f}%" if tot else "-")
            L.append(f"| {gr} | " + " | ".join(cells[t][0] for t, _ in recs) + " | "
                     + " | ".join(cells[t][1] for t, _ in recs) + " |")
        d = {t: f"{run.mean([run.dispersion([ts.ws(a[f['group']][f['id']]) for _, a in sorted(src[s].items())]) for s in full for f in longs]):.3f}"
             if src else "-" for t, src in recs}
        L.append(f"\nLong texts: {d['single']} in single, {d['b2']} in benchmark 2, {d['graph']} in graph.")
        notvalid = {t: str(sum(not a["validate"]["valid"] for s in full for a in src[s].values())) if src else "-"
                    for t, src in (("b2", old), ("graph", new))}
        L.append(f"Records judged not valid: {notvalid['b2']} in benchmark 2, {notvalid['graph']} in graph, out of "
                 f"{len(full) * REPS}.\n")
        L.append("### Split\n")
        L.append("Dispersion: mean of 1 − ROUGE-L between the repetitions (0 = same text). Same text: samples whose "
                 "section is the same in all the repetitions. Fields: fields of the labels in all the repetitions / in "
                 "some / in none. Copied: median share of the report in the section."
                 + (" Overlap: lines chosen in both / lines chosen in either, mean over the pairs of repetitions."
                    if version in NUMBERS else "") + ("" if test else " There is no test of this prompt outside the graph.")
                 + "\n")
        head = "| Section | Dispersion b2 | test | graph | Same text b2 | test | graph | Fields b2 | test | graph | " \
               "Copied b2 | test | graph |" + (" Overlap test | graph |" if version in NUMBERS else "")
        L.append(head)
        L.append("|" + "---|" * (head.count("|") - 1))
        srcs = {"b2": {s: {r: a["split"] for r, a in old[s].items()} for s in full} if old else None,
                "test": {s: {r: a["split"] for r, a in test[s].items()} for s in full} if test else None,
                "graph": {s: {r: a["split"] for r, a in new[s].items()} for s in full}}
        if version in NUMBERS:
            nums = {"test": {s: {r: a["numbers"] for r, a in test[s].items()} for s in full} if test else None,
                    "graph": {s: {r: numbers_by_section(a["split"]["numbers"], groups, fields) for r, a in new[s].items()}
                              for s in full}}
        for gr in groups + ["all"]:
            cells = {}
            for t, src in srcs.items():
                if src is None:
                    cells[t] = ("-", "-", "-", "-")
                    continue
                disp, same, cov, cop = [], 0, [0, 0, 0], []
                for s in full:
                    reps = [a for _, a in sorted(src[s].items())]
                    tx = [ts.ws("\n".join(a[g] for g in groups)) if gr == "all" else ts.ws(a[gr]) for a in reps]
                    disp.append(run.dispersion(tx))
                    same += len(set(tx)) == 1
                    for g in (groups if gr == "all" else [gr]):
                        cov = [x + y for x, y in zip(cov, ts.coverage([a[g] for a in reps], labels[s], labs[g]))]
                    cop.append(st.mean(len(x) for x in tx) / max(1, len(ts.ws(text[s]))))
                tot = sum(cov) or 1
                cells[t] = (f"{run.mean(disp):.3f}" if full else "-", f"{same}/{len(full)}",
                            "/".join(f"{100 * x / tot:.0f}%" for x in cov), f"{100 * st.median(cop):.1f}%" if cop else "-")
            row = [gr] + [cells[t][i] for i in range(4) for t in ("b2", "test", "graph")]
            if version in NUMBERS:
                for t in ("test", "graph"):
                    if nums[t] is None:
                        row.append("-")
                        continue
                    o = []
                    for s in full:
                        sets = [(set().union(*a.values()) if gr == "all" else set(a[gr]))
                                for _, a in sorted(nums[t][s].items())]
                        for i in range(len(sets)):
                            for j in range(i + 1, len(sets)):
                                u = sets[i] | sets[j]
                                o.append(len(sets[i] & sets[j]) / len(u) if u else 1.0)
                    row.append(f"{run.mean(o):.2f}" if o else "-")
            L.append("| " + " | ".join(row) + " |")
        L.append("")
    L.append(f"Files of the line numbers left by failed attempts, deleted at the end: {left_before}.\n")
    (HERE / "report.md").write_text("\n".join(L), encoding="utf-8")
    print(f"written {HERE / 'report.md'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report-only", action="store_true")
    ap.add_argument("--model", nargs="+", choices=MODELS, help="only these models")
    args = ap.parse_args()
    cfg = run.load_config()
    groups, fields = run.load_fields()
    entries = {m["name"]: m for m in cfg["models"] if m["name"] in MODELS}
    names = args.model or list(MODELS)
    samples = [s for s in run.load_samples(cfg) if s["id"] in SAMPLES]
    if len(samples) != len(SAMPLES):
        sys.exit("some samples are not in the dataset")
    left = 0
    if not args.report_only:
        signal.signal(signal.SIGINT, run.on_interrupt)
        byid = {s["id"]: s for s in samples}
        for name in names:
            version = PROMPT[name]
            outdir = HERE / "results" / tag(name)
            outdir.mkdir(parents=True, exist_ok=True)
            gpath = HERE / "graphs" / tag(name) / "split.yml"
            gpath.parent.mkdir(parents=True, exist_ok=True)
            entry = entry_of(entries[name])
            gpath.write_text(yaml.dump(graph(entry, groups, fields, version), Dumper=run._Dumper,
                                       sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")
            jobs = [("split", gpath, outdir / "answers.jsonl")]
            if name in REASONING:
                spath = gpath.parent / "single.yml"
                spath.write_text(yaml.dump(run.graph_single(entry, groups, fields), Dumper=run._Dumper,
                                           sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")
                jobs.append(("single", spath, outdir / "single.jsonl"))
            for config, path, answers in jobs:
                chk = subprocess.run([run.A_GRAPH, "--check", str(path)], capture_output=True, text=True, cwd=run.BASE)
                if chk.returncode != 0:
                    sys.exit(f"{path}: {chk.stdout}{chk.stderr}")
            for config, path, answers in jobs:
                done = done_of(answers)
                todo = [(s, r) for s in SAMPLES for r in range(REPS) if (s, r) not in done]
                print(f"== {name}, {config}, prompt {version}"
                      + (f", reasoning {REASONING[name]}" if name in REASONING else "") + f": {len(todo)} runs to do",
                      flush=True)
                with ThreadPoolExecutor(cfg.get("parallel", 4)) as ex:
                    for f in as_completed([ex.submit(one, name, version, path, byid[s], r, groups, fields, cfg, outdir,
                                                     config) for s, r in todo]):
                        f.result()
                if run.STOP.is_set() or FATAL.is_set():
                    break
            if run.STOP.is_set() or FATAL.is_set():
                print("stopped: a fatal error, see fails.csv" if FATAL.is_set() else "stopped: run it again to resume")
                break
        for p in FOLDER.glob("split-*.json"):   # left by attempts that failed before the output utility of split
            left += 1
            p.unlink()
    report([n for n in MODELS if (HERE / "results" / tag(n) / "answers.jsonl").exists()], groups, fields, samples, left)


if __name__ == "__main__":
    main()

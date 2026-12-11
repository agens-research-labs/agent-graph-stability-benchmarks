"""Model-free checks of the run of 4 December 2026 (results/run_2026-12-04_14-18-03), written after the run for the
reviewers. It calls no model and changes no file of the project; the copy of point 5 goes to a temporary folder.

1. Answers: every model and configuration has 108 reports x 10 repetitions, with no duplicate and no failure.
2. Files: the files kept by the run (kept/) match after documented metadata edits.
3. Input tokens: the input tokens of every agent are the same in the 10 repetitions of a report, an indirect check of the input. Valid for Haiku only: Ollama counts only the tokens not already in its cache, so for gemma the count
   falls after the first repetition (point 4 covers gemma).
4. Utilities: the chain of every agent (clean.py, then rules.py with the agent's arguments), run twice on every report
   as separate processes, as a-graph runs it, gives the same text.
5. Report: written again from a copy of the answers, it is identical to the report of the run.
6. Single node on two days: the single node of benchmark v4 (1 December 2026) against that of this run.

Run: python3 check_run.py > check_run_out.txt   (about two minutes)
"""
import csv
import hashlib
from published_metadata import published
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

RG = Path(__file__).resolve().parent
B = RG.parent
RUN_NAME = "results/run_2026-12-04_14-18-03"
RUN = RG / RUN_NAME
OUT = RUN / "rules_graph/output"
OBS = RUN / "rules_graph/observability"
MODELS = ["gemma4-31b-cloud", "haiku-5.5-cloud"]
CONFIGS = ["single", "rules", "rules_people3"]
V4_REPORT = B / "benchmark-3/results/run_2026-12-01_12-17-56/report"
csv.field_size_limit(sys.maxsize)

print("== 1. Answers")
for m in MODELS:
    for c in CONFIGS:
        recs = [json.loads(l) for l in open(OUT / m / f"{c}.jsonl", encoding="utf-8")]
        keys = Counter((r["sample"], r["rep"]) for r in recs)
        reps = Counter(s for s, _ in keys)
        nodes = Counter(tuple(sorted(r["answers"])) for r in recs)
        print(f"{m:18s} {c:14s} records {len(recs)}, unique {len(keys)}, duplicates {sum(v > 1 for v in keys.values())}, "
              f"reports {len(reps)}, with 10 repetitions {sum(v == 10 for v in reps.values())}, nodes {list(nodes)}")
    fails = list(csv.DictReader(open(OUT / m / "fails.csv", encoding="utf-8")))
    processed = list(csv.DictReader(open(OUT / m / "processed.csv", encoding="utf-8")))
    print(f"{m}: processed.csv rows {len(processed)}, fails.csv rows {len(fails)}")

print("\n== 2. Files kept by the run against the files of the project")
# The folders were renamed for publication after the run (see check_kept.py in the parent folder): a kept file is
# compared with the live one after the same renaming of its path and of the folder names in its text.
RENAMED = {"realkie-containment": "benchmark-1-2", "benchmark-v4": "benchmark-3", "rules-graph": "benchmark-4"}



def normalized(kept_file, live):
    text = kept_file.read_text(encoding="utf-8")
    for a, b in RENAMED.items():
        text = text.replace(a, b)
    return published(text, live)


kept = RUN / "kept"
same, after, other = 0, 0, []
for p in sorted(kept.rglob("*")):
    if p.is_file() and p.name != "a-graph-version.txt":
        rel = p.relative_to(kept).parts
        live = B.joinpath(RENAMED.get(rel[0], rel[0]), *rel[1:])
        if live.exists() and p.read_bytes() == live.read_bytes():
            same += 1
        elif live.exists() and normalized(p, live) == live.read_text(encoding="utf-8"):
            after += 1
        else:
            other.append(str(live.relative_to(B)))
print(f"identical {same}, identical after documented path and description edits {after}, different or missing {len(other)} {other}; "
      f"{(kept / 'a-graph-version.txt').read_text().strip()}")

print("\n== 3. Input tokens of every report x node in the 10 repetitions (Haiku; gemma for comparison)")
for m in MODELS:
    for c in CONFIGS:
        tok, reps, cur = defaultdict(set), defaultdict(set), None
        for l in open(OBS / m / f"{c}.log", encoding="utf-8"):
            h = re.match(r"==== (\w+) rep (\d+) \| (\w+)", l)
            if h:
                cur = h.group(1), int(h.group(2)), h.group(3)
                continue
            if l.startswith("{") and '"node.end"' in l and cur[2] == "ok":
                d = json.loads(l)
                tok[(cur[0], d["node"])].add(d["input_tokens"])
                reps[(cur[0], d["node"])].add(cur[1])
        varying = Counter(node for (_, node), v in tok.items() if len(v) > 1)
        print(f"{m:18s} {c:14s} report x node {len(tok)}, with 10 repetitions {sum(len(v) == 10 for v in reps.values())}, "
              f"same input tokens in all {sum(len(v) == 1 for v in tok.values())}; varying, by node {dict(varying)}")

print("\n== 4. Utility chain of every agent, run twice on every report")
rows = list(csv.DictReader(open(B / "benchmark-1-2/data/test.csv", newline="", encoding="utf-8")))
ARGS = [["identity"], ["addresses"], ["people", "identity"], ["finances", "identity"], ["texts"],
        ["examiner", "identity"], ["trustees", "identity"], ["others", "identity"]]


def call(cmd, text):
    r = subprocess.run(cmd, input=json.dumps({"text": text}), capture_output=True, text=True, check=True)
    return json.loads(r.stdout)["text"]


same = differ = 0
for r in rows:
    for a in ARGS:
        outs = [call(["python3", str(RG / "utilities/rules.py"), *a],
                     call(["python3", str(B / "benchmark-1-2/utilities/clean.py")], r["text"])) for _ in range(2)]
        same += outs[0] == outs[1]
        differ += outs[0] != outs[1]
print(f"reports {len(rows)}, texts compared {same + differ}: identical {same}, different {differ}")

print("\n== 5. Report written again from a copy of the answers")
spec = importlib.util.spec_from_file_location("run_rules", RG / "run_rules.py")
rr = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0]]
spec.loader.exec_module(rr)
cfg = rr.load_config()
groups, fields = rr.load_fields()
samples = rr.run.load_samples(cfg)
pr = json.loads((RG / "progress.json").read_text(encoding="utf-8"))
if pr["run"] != RUN_NAME:
    sys.exit(f"progress.json names {pr['run']}, not {RUN_NAME}")
with tempfile.TemporaryDirectory() as tmp:
    copy = Path(tmp)
    shutil.copytree(RUN / "rules_graph", copy / "rules_graph")
    rr.write_report(cfg, pr, copy, samples, groups, fields)
    for f in sorted((RUN / "report").iterdir()):
        print(f"{f.name}: {'identical' if f.read_bytes() == (copy / 'report' / f.name).read_bytes() else 'DIFFERENT'}")

print("\n== 6. Single node on two days: benchmark v4 (1 December 2026) and this run (4 December 2026)")
for m in MODELS:
    v4 = (V4_REPORT / f"{m}.md").read_text(encoding="utf-8")
    now = (RUN / "report" / f"{m}.md").read_text(encoding="utf-8")
    e_v4 = re.search(r"\| Mean entropy of the 26 short fields \| (\d+) \| ([\d.]+) \|", v4)
    e_now = re.search(r"\| Mean entropy of the 26 short fields \| rules \| (\d+) \| ([\d.]+) \|", now)
    v_v4 = re.search(r"^\| single \| \d+ \| ([\d.]+%) \|", v4, re.M)
    v_now = re.search(r"^\| single \| \d+ \| ([\d.]+%) \|", now, re.M)
    print(f"{m:18s} mean entropy of the 26 short fields: v4 {e_v4.group(2)} ({e_v4.group(1)} reports), "
          f"this run {e_now.group(2)} ({e_now.group(1)} reports); empty values: v4 {v_v4.group(1)}, this run {v_now.group(1)}")

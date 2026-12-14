"""Candidate equivalences of the mentions of list fields (PROTOCOL.md, "Annotated items", list fields, step 2).

For every report of test.csv and val.csv and every list field: the distinct labelled mentions after run.norm_text;
every pair of them that the lenient criterion (context-test/recognition.py, version 4, function same, in either
order) judges the same is a candidate. Model-free: reads only the two CSV files and fields.yml.

Run: python3 list_candidates.py            writes list_candidates.csv (columns same and note empty)
The judgments by hand are written in list_equivalences.csv, a copy of list_candidates.csv with the column same
filled (yes / no); annotation_agreement.py checks that its pairs are exactly the candidates of this script.
"""
import csv
import importlib.util
import itertools
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PARTITIONS = {"test": ROOT / "benchmark-1-2" / "data" / "test.csv",
              "val": ROOT / "rules-unseen" / "data" / "val.csv"}
csv.field_size_limit(sys.maxsize)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    argv, sys.argv = sys.argv, ["x"]
    try:
        spec.loader.exec_module(module)
    finally:
        sys.argv = argv
    return module


run = load("run", ROOT / "benchmark-1-2" / "run.py")
sys.path.insert(0, str(ROOT / "context-test"))
import recognition  # noqa: E402


def list_fields():
    _, fields = run.load_fields()
    return {f["label"]: f for f in fields if f["type"] == "list"}


def candidates():
    lab2f = list_fields()
    out = []
    for part, path in PARTITIONS.items():
        with open(path, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        for r in rows:
            report = Path(r["document_path"]).stem
            mentions = {}
            for lab in json.loads(r["labels"]):
                f = lab2f.get(lab["label"])
                if not f:
                    continue
                n = run.norm_text(lab["text"])
                if n:
                    mentions.setdefault(f["id"], {}).setdefault(n, lab["text"])
            for fid in sorted(mentions):
                ms = mentions[fid]
                for a, b in itertools.combinations(sorted(ms), 2):
                    if recognition.same(run, "list", a, b, fid) or recognition.same(run, "list", b, a, fid):
                        out.append({"partition": part, "report": report, "field": fid,
                                    "mention_a": ms[a], "mention_b": ms[b], "same": "", "note": ""})
    return out


def main():
    rows = candidates()
    with open(HERE / "list_candidates.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["partition", "report", "field", "mention_a", "mention_b", "same", "note"])
        w.writeheader()
        w.writerows(rows)
    by = {}
    for r in rows:
        by[(r["partition"], r["field"])] = by.get((r["partition"], r["field"]), 0) + 1
    print(f"{len(rows)} candidate pairs: " + ", ".join(f"{p} {f} {n}" for (p, f), n in sorted(by.items())))


if __name__ == "__main__":
    main()

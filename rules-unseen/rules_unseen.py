"""Do the keyword rules of benchmark 4 keep the labelled values on reports never used to write them? (9 December 2026)

Model-free. The rules (benchmark-4/utilities/rules.py) were written and corrected by reading the 108 reports of the test
part of RealKIE charities. Here they are applied, unchanged, to the train and val parts of the same dataset, which were
never in this project before 9 December 2026.

For every report and every short field (26), with graph A (rules) and graph B (rules_people3), the pair is:
  covered    = the labelled value is in the lines the agent of the field receives (single-value fields: any labelled
               value; list fields: all of them)
  missed     = labelled, not in the agent's lines
  unlabelled = no labelled value in the report
This is the classification of benchmark-4/empties.py, lines 37-56, with the same text normalisation.
It also gives the median share of the report's lines that each agent receives: a rule that took every line would cover
every value.

Check of the code: on test.csv the script must give 1,577 (graph A) and 1,568 (graph B) covered pairs out of 1,707, the
numbers of benchmark-4/empties_out.txt; otherwise it stops.

Run: python3 rules_unseen.py > out.txt
"""
import csv
import hashlib
import importlib.util
import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RG = ROOT / "benchmark-4"

spec = importlib.util.spec_from_file_location("run_rules", RG / "run_rules.py")
rr = importlib.util.module_from_spec(spec); sys.argv = ["x"]; spec.loader.exec_module(rr)
sys.path.insert(0, str(RG / "utilities")); import rules
sys.path.insert(0, str(rr.BENCH / "utilities")); from clean import clean
csv.field_size_limit(sys.maxsize)

TEST = rr.BENCH / "data" / "test.csv"
TEST_MD5 = "5e465b62a17740351321ba6270cf5fa6"
VAL_MD5 = "25bd41cb33da365bf369541365c1206a"     # ETag of charities/val.csv in the public bucket (single-part upload)
EXPECTED_TEST = {"rules": 1577, "rules_people3": 1568, "labelled": 1707}

groups, fields = rr.load_fields()
short = [f for f in fields if f["type"] != "long_text"]
lab2f = {f["label"]: f for f in fields}
W = lambda s: " " + " ".join(re.findall(r"\w+", s.lower())) + " "
AGENT_RULES = {"identity": ["identity"], "addresses": ["addresses"], "people": ["people", "identity"],
               "finances": ["finances", "identity"], "texts": ["texts"],
               "examiner": ["examiner", "identity"], "trustees": ["trustees", "identity"], "others": ["others", "identity"]}


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def measure(rows):
    cls = {}                                  # (graph, doc, field) -> class
    share = defaultdict(list)                 # agent -> share of lines, per report
    other_labels = defaultdict(int)
    for r in rows:
        doc = Path(r["document_path"]).stem
        cleaned = clean(r["text"])
        L = cleaned.splitlines()
        need = defaultdict(set)
        for l in json.loads(r["labels"]):
            f = lab2f.get(l["label"])
            if f is None:
                other_labels[l["label"]] += 1
            elif f["type"] != "long_text" and W(l["text"]).strip():
                need[f["id"]].add(W(l["text"]))
        sel, actual = {}, {}
        for g in rr.GRAPHS:
            for f in short:
                agent = rr.node_of(g, f)
                if agent not in sel:
                    keys = AGENT_RULES[agent]
                    sel[agent] = set().union(*(rules.select(L, k) for k in keys))
                    # Match rules.py, including section order, duplicate lines and headers.
                    parts = [rules.text_for(cleaned, k).strip() or "(nothing)" for k in keys]
                    actual[agent] = W(parts[0] if len(keys) == 1 else "\n\n".join(
                        f"{k.upper()}:\n{part}" for k, part in zip(keys, parts)))
                txt = W("\n".join(L[i] for i in sorted(sel[agent])))
                vs = need.get(f["id"])
                if not vs:
                    c = "unlabelled"
                else:
                    match = all if f["type"] == "list" else any
                    covered = match(v in actual[agent] for v in vs)
                    if covered != match(v in txt for v in vs):
                        sys.exit(f"coverage mismatch: {g}, {doc}, {f['id']}")
                    c = "covered" if covered else "missed"
                cls[(g, doc, f["id"])] = c
        n = len(L) or 1
        for agent, idx in sel.items():
            share[agent].append(len(idx) / n)
    return cls, share, other_labels


def report(name, rows, cls, share, other_labels):
    docs = [Path(r["document_path"]).stem for r in rows]
    print(f"\n===== {name}: {len(rows)} reports")
    if len(set(docs)) != len(docs):
        print("WARNING: two reports have the same document_path")
    if other_labels:
        print("labels not in fields.yml (not measured): " + ", ".join(f"{k} {v}" for k, v in sorted(other_labels.items())))
    tot = {}
    for g in rr.GRAPHS:
        c = defaultdict(int)
        for (gg, _, _), v in cls.items():
            if gg == g:
                c[v] += 1
        lab = c["covered"] + c["missed"]
        tot[g] = (c["covered"], lab)
        print(f"{g:14s} covered {c['covered']:5d} / {lab:5d} labelled = {100 * c['covered'] / lab:5.1f}%   "
              f"missed {c['missed']}   unlabelled {c['unlabelled']}")
    print("\nper field (covered / labelled)")
    print(f"{'field':32s} {'agent A':9s} {'graph A':>14s} {'agent B':9s} {'graph B':>14s}")
    for f in short:
        out = []
        for g in rr.GRAPHS:
            cov = sum(1 for (gg, _, ff), v in cls.items() if gg == g and ff == f["id"] and v == "covered")
            lab = sum(1 for (gg, _, ff), v in cls.items() if gg == g and ff == f["id"] and v != "unlabelled")
            pct = f"{100 * cov / lab:5.1f}%" if lab else "    -"
            out.append(f"{rr.node_of(g, f):9s} {cov:4d}/{lab:4d} {pct}")
        print(f"{f['id']:32s} " + " ".join(out))
    print("\nmedian share of the report's lines each agent receives")
    for agent in sorted(share):
        print(f"  {agent:10s} {100 * statistics.median(share[agent]):5.1f}%")
    return tot


def main():
    if hashlib.md5(TEST.read_bytes()).hexdigest() != TEST_MD5:
        sys.exit(f"{TEST}: md5 differs from {TEST_MD5}")
    val = HERE / "data" / "val.csv"
    if hashlib.md5(val.read_bytes()).hexdigest() != VAL_MD5:
        sys.exit(f"{val}: md5 differs from {VAL_MD5}")
    test_rows = read(TEST)
    test_ids = {Path(r["document_path"]).stem for r in test_rows}

    print("Keyword rules of benchmark 4 on reports never used to write them (model-free).")
    for path in (HERE / "data" / "train.csv", val):
        print(f"{path.name}: sha256 {hashlib.sha256(path.read_bytes()).hexdigest()}")

    cls, share, other = measure(test_rows)
    tot = report("test (check of the code)", test_rows, cls, share, other)
    for g in rr.GRAPHS:
        if tot[g] != (EXPECTED_TEST[g], EXPECTED_TEST["labelled"]):
            sys.exit(f"check failed: {g} gives {tot[g]}, expected ({EXPECTED_TEST[g]}, {EXPECTED_TEST['labelled']})")
    print("\ncheck passed: same numbers as benchmark-4/empties_out.txt")

    for name in ("val", "train"):
        rows = read(HERE / "data" / f"{name}.csv")
        shared = test_ids & {Path(r["document_path"]).stem for r in rows}
        if shared:
            print(f"\nWARNING: {len(shared)} reports of {name} are also in test")
        report(name, rows, *measure(rows))


if __name__ == "__main__":
    main()

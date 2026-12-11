#!/usr/bin/env python3
"""Where the answers of split vary in benchmark v4 (read-only, no model): the run of 1 December 2026.

A. Lines given by split for each field: over the 10 repetitions, lines given in all of them (stable) or only in some
   (unstable), by class of line (classes of split-line-test).
B. Lines received by each agent: unstable received lines, and how many of them split never gave for a field of the
   group (only added by a window).
C. For each labelled short field: whether at least one labelled line reaches the agent in all, some or none of the
   repetitions, whether the full input text is the same, and the answer entropy in split and split_fixed.
"""
import csv
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
RUN = ROOT / "benchmark-3" / "results" / "run_2026-12-01_12-17-56"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


tsl = load("tsl", ROOT / "split-line-test" / "test_split_line.py")
rw = load("rw", ROOT / "benchmark-3" / "utilities" / "rebuild_windows.py")
run, ts = tsl.run, tsl.ts
groups, fields = run.load_fields()
G = {gr: [f for f in fields if f["group"] == gr] for gr in groups}
cfg = run.load_config()
samples = {s["id"]: s for s in run.load_samples(cfg)}
with open(run.BASE / cfg["dataset"]["path"], newline="", encoding="utf-8") as f:
    labels = {Path(r["document_path"]).stem: json.loads(r["labels"]) for r in csv.DictReader(f)}
CLASSES = ["labelled", "same value", "years", "other field", "near", "other", "field not labelled"]
GROUPS_WITH_IDENTITY = ("people", "finances")


def answers(model, config):
    out_dir = RUN / "benchmark_v4" / "output" / model
    done = {(r["sample"], int(r["rep"])) for r in csv.DictReader(open(out_dir / "processed.csv")) if r["config"] == config}
    a = defaultdict(dict)
    for line in open(out_dir / f"{config}.jsonl", encoding="utf-8"):
        r = json.loads(line)
        if (r["sample"], r["rep"]) in done:
            a[r["sample"]][r["rep"]] = r["answers"]
    return {s: v for s, v in a.items() if len(v) == 10}


def pct(a, b):
    return f"{100 * a / b:.1f}%" if b else "n/a"


for model in ("gemma4-31b-cloud", "haiku-5.5-cloud"):
    sp, fx = answers(model, "split"), answers(model, "split_fixed")
    win = json.load(open(ROOT / "benchmark-3" / "windows" / f"{model}.json"))["windows"]
    print(f"\n######## {model}: {len(sp)} reports complete in split, {len(fx)} in split_fixed")
    A = {gr: {"stable": Counter(), "unstable": Counter()} for gr in groups}
    presence = {gr: Counter() for gr in groups}
    B = {gr: Counter() for gr in groups}
    C = defaultdict(lambda: defaultdict(list))
    for s, reps in sp.items():
        t = tsl.truth(samples[s]["text"], labels[s], fields)
        lines = t["lines"]
        n = len(lines)
        nums = {r: reps[r]["split"]["numbers"] for r in reps}
        section_lines = {}
        for gr, fs in G.items():
            for f in fs:
                per = [{x for x in nums[r].get(f["id"], []) if isinstance(x, int) and 1 <= x <= n} for r in reps]
                presence[gr][sum(1 for p in per if p)] += 1
                union, core = set().union(*per), set.intersection(*per)
                for x in union:
                    cls = tsl.classify(f["id"], f["type"], x, t)[0] if f["id"] in t["lab"] else "field not labelled"
                    A[gr]["stable" if x in core else "unstable"][cls] += 1
            # B: lines received by the agent of the group (its own section)
            got = {}
            for r in reps:
                sec = rw.sections(nums[r], lines, {gr: [{"id": f["id"]} for f in fs]}, win)[gr]
                given = {x for f in fs for x in nums[r].get(f["id"], []) if isinstance(x, int) and 1 <= x <= n}
                rec = set()
                for f in fs:
                    k = win[f["id"]]
                    for x in nums[r].get(f["id"], []):
                        if isinstance(x, int) and 1 <= x <= n:
                            rec.update(range(max(1, x - k), min(n, x + k) + 1))
                assert sec == "\n".join(lines[y - 1] for y in sorted(rec))
                assert sec == (reps[r]["split"][gr] or "")
                got[r] = (rec, given)
            section_lines[gr] = {r: rec for r, (rec, _) in got.items()}
            union = set().union(*(rec for rec, _ in got.values()))
            core = set.intersection(*(rec for rec, _ in got.values()))
            ever_given = set().union(*(given for _, given in got.values()))
            B[gr]["received"] += len(union)
            B[gr]["stable"] += len(core)
            for y in union - core:
                B[gr]["unstable, given by split for the group in some repetition" if y in ever_given
                      else "unstable, only added by a window"] += 1
        # C: use the same sections and whitespace handling as section.py.
        for gr, fs in G.items():
            sections = (gr, "identity") if gr in GROUPS_WITH_IDENTITY else (gr,)
            input_lines = [set().union(*(section_lines[key][r] for key in sections)) for r in reps]
            input_texts = {tuple((a["split"][key] or "").strip() or "(nothing)" for key in sections)
                           for a in reps.values()}
            text_state = "same text" if len(input_texts) == 1 else "text varies"
            for f in fs:
                if f["type"] == "long_text" or f["id"] not in t["lab"]:
                    continue
                labd = t["lab"][f["id"]]
                reach = sum(1 for lines in input_lines if lines & labd)
                state = "all 10" if reach == 10 else "none" if reach == 0 else "some"
                e_split = run.entropy([run.value(f, reps[r][gr][f["id"]]) for r in sorted(reps)])
                e_fix = (run.entropy([run.value(f, fx[s][r][gr][f["id"]]) for r in sorted(fx[s])])
                         if s in fx else float("nan"))
                C[gr][(state, text_state)].append((e_split, e_fix))

    print("\nA. Lines given by split, over the 10 repetitions (report x field x line)")
    print("| Group | lines | stable (given in all 10) | unstable | unstable by class |")
    print("|---|---|---|---|---|")
    for gr in groups:
        st, un = A[gr]["stable"], A[gr]["unstable"]
        tot = sum(st.values()) + sum(un.values())
        cls = ", ".join(f"{c} {pct(un[c], sum(un.values()))}" for c in CLASSES if un[c])
        print(f"| {gr} | {tot} | {pct(sum(st.values()), tot)} | {pct(sum(un.values()), tot)} | {cls} |")
    print("\n   stable lines by class:")
    for gr in groups:
        st = A[gr]["stable"]
        print(f"   {gr}: " + ", ".join(f"{c} {pct(st[c], sum(st.values()))}" for c in CLASSES if st[c]))
    print("\n   repetitions in which split gives at least one line for the field (report x field):")
    for gr in groups:
        p = presence[gr]
        tot = sum(p.values())
        print(f"   {gr}: all 10 {pct(p[10], tot)}, none {pct(p[0], tot)}, some {pct(tot - p[10] - p[0], tot)}")

    print("\nB. Lines received by each agent (report x section x line)")
    for gr in groups:
        b = B[gr]
        un = b["received"] - b["stable"]
        print(f"   {gr}: received {b['received']}, stable {pct(b['stable'], b['received'])}, unstable {un}: "
              f"given by split {b['unstable, given by split for the group in some repetition']}, "
              f"only window {b['unstable, only added by a window']}")

    print("\nC. Labelled short fields: at least one labelled line in the full input, input text, entropy of the field")
    print("| Group | at least one labelled line reaches the agent | full input text | pairs | entropy in split | entropy in split_fixed |")
    print("|---|---|---|---|---|---|")
    allp = [k for gr in groups for k, v in C[gr].items() for _ in v]
    print(f"   at least one labelled line reaches the agent in all 10 repetitions: {sum(k[0] == 'all 10' for k in allp)} of "
          f"{len(allp)} labelled short fields (report x field)")
    for gr in groups:
        for key in sorted(C[gr]):
            v = C[gr][key]
            es = sum(a for a, _ in v) / len(v)
            ef = [b for _, b in v if b == b]
            print(f"| {gr} | {key[0]} | {key[1]} | {len(v)} | {es:.3f} | "
                  f"{(sum(ef) / len(ef)) if ef else float('nan'):.3f} |")

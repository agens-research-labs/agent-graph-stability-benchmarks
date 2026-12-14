#!/usr/bin/env python3
"""How much of the dependence of the answer on the input a feature of the input keeps (PROTOCOL.md). Model-free.

Step 1 (approved 14 December 2026): the controls and the preliminary count, --count. Step 2 (approved the same day,
after the review of the count): the measures I(Y;X), I(Y;f(X)), their difference and the shuffles.

    python3 context_features.py --count > out_count.txt     # controls, then the count; writes nothing else
    python3 context_features.py > out.txt                   # controls, count and measures

Read only: the results of multi-input-test/, the answers of benchmark 3 (1 December 2026), test.csv. The reports of
multi-input-test are rebuilt with run_multi.write_report and kept in memory: Path.write_text is replaced while it runs.
The md5 of every file read is checked before and after.
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import pathlib
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MI = ROOT / "multi-input-test"
sys.path.insert(0, str(HERE))
import features as F  # noqa: E402

csv.field_size_limit(sys.maxsize)

spec = importlib.util.spec_from_file_location("run_multi", MI / "run_multi.py")
rm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rm)
run = rm.run

# (results folder, model, agent, saved report, role); the first three are the main runs (PROTOCOL.md, "Data")
RUNS = [("gemma4-31b-cloud-random", "gemma4-31b-cloud", "people", "report.md", None, "main"),
        ("haiku-5.5-cloud-random", "haiku-5.5-cloud", "people", "report.md", "haiku-5.5-cloud", "main"),
        ("haiku-5.5-cloud-finances-random", "haiku-5.5-cloud", "finances", "report.md", None, "main"),
        ("haiku-5.5-cloud", "haiku-5.5-cloud", "people", "report-threshold.md", None, "secondary")]
# benchmark-3/empties_fixed_out.txt: covered, missed, unlabelled on the texts of split_fixed, all 26 short fields
EMPTIES_FIXED = {"gemma4-31b-cloud": (1584, 102, 1096), "haiku-5.5-cloud": (1593, 114, 1101)}
WITH_IDENTITY = ("people", "finances")


def fail(msg):
    sys.exit(f"STOPPED: {msg}")


# ---------------------------------------------------------------- integrity


def inputs():
    # the locks the scripts make at every start and the caches of Python are not results (bench.py: LOCKS)
    keep = lambda p: p.is_file() and p.name not in (".run.lock", ".lock") and "__pycache__" not in p.parts
    files = [p for p in sorted((MI / "results").rglob("*")) if keep(p)]
    files += [p for p in sorted((rm.V4_RUN / rm.V4_NAME / "output").rglob("*")) if keep(p)]
    files += [MI / "run_multi.py", rm.BENCH / "run.py", rm.BENCH / "benchmark_config.yml", rm.BENCH / "fields.yml",
              rm.BENCH / "utilities" / "section.py", rm.BENCH / "data" / "test.csv",
              ROOT / "benchmark-3" / "empties_fixed_out.txt"]
    return files


def md5s():
    return {str(p.relative_to(ROOT)): hashlib.md5(p.read_bytes()).hexdigest() for p in inputs()}


def digest(d):
    return hashlib.md5("".join(f"{k} {v}\n" for k, v in sorted(d.items())).encode()).hexdigest()


# ---------------------------------------------------------------- reports of multi-input-test, rebuilt in memory


def rebuild_report(cfg, fields, R, folder, model, name, compare, captured):
    """run_multi.write_report with Path.write_text kept in memory; run_multi.measures recorded, to compare I(Y;X)."""
    out = MI / "results" / folder
    contexts = json.loads((out / "contexts.json").read_text(encoding="utf-8"))
    ofile = out / "order.txt"
    order = ofile.read_text(encoding="utf-8").strip() if ofile.exists() else ""
    store = {}
    wt, measures = pathlib.Path.write_text, rm.measures

    def write_text(self, data, encoding=None, errors=None, newline=None):
        store[str(self)] = data
        return len(data)

    def recorded(ctx, o, per, r):
        res = measures(ctx, o, per, r)
        captured.setdefault(str(o), res)
        return res

    pathlib.Path.write_text, rm.measures = write_text, recorded
    try:
        rm.write_report(cfg, model, contexts, out, fields, R, name, order,
                        MI / "results" / compare if compare else None)
    finally:
        pathlib.Path.write_text, rm.measures = wt, measures
    target = str(out / name)
    if set(store) != {target}:
        fail(f"{folder}: write_report wrote {sorted(store)}")
    return store[target] == (out / name).read_text(encoding="utf-8")


# ---------------------------------------------------------------- data


def labels_by_report():
    rows = csv.DictReader(open(rm.BENCH / "data" / "test.csv", newline="", encoding="utf-8"))
    return {Path(r["document_path"]).stem: json.loads(r["labels"]) for r in rows}


def raw_text(split, group):
    """The text as empties_fixed.py builds it: the section, then the section identity after a new line."""
    return (split.get(group) or "") + ("\n" + (split.get("identity") or "") if group in WITH_IDENTITY else "")


def check_criterion(cfg, fields, labels, lab2f):
    """The criterion of features.py on the texts of split_fixed of benchmark 3 must give again the class counts of
    benchmark-3/empties_fixed_out.txt."""
    short = [f for f in fields if f["type"] != "long_text"]
    R = cfg["repetitions"]
    lines = []
    run.BENCH.setdefault("single", rm.V4_NAME)      # run_multi reads only split and split_fixed; in memory only
    for m, expected in EMPTIES_FIXED.items():
        processed = run.read_csv(rm.V4_RUN / rm.V4_NAME / "output" / m / "processed.csv")
        ans = {c: run.read_answers(rm.V4_RUN, m, c, processed) for c in ("single", "split_fixed", "split")}
        base = defaultdict(set)
        for (s, r), rec in ans["split_fixed"].items():
            base[s].add(rec["base_rep"])
        used = sorted(s for s in labels if all(all((s, r) in ans[c] for r in range(1, R + 1))
                                                for c in ("single", "split_fixed")))
        if any(len(base[s]) != 1 for s in used):
            fail(f"{m}: more than one base repetition")
        n = {True: 0, False: 0, None: 0}
        for s in used:
            sp = ans["split"][(s, int(next(iter(base[s]))))]["answers"]["split"]
            for f in short:
                n[F.covered(raw_text(sp, f["group"]), F.annotated_values(labels[s], f["id"], lab2f), f["type"])] += 1
        got = (n[True], n[False], n[None])
        ok = got == expected
        lines.append(f"- {m}: {len(used)} reports; covered {got[0]}, missed {got[1]}, unlabelled {got[2]}; "
                     f"empties_fixed_out.txt {expected[0]}, {expected[1]}, {expected[2]}: {'equal' if ok else 'DIFFERENT'}")
        if not ok:
            print("\n".join(lines))
            fail("the criterion does not give again the counts of empties_fixed_out.txt")
    return lines


# ---------------------------------------------------------------- count


def count(folder, agent, contexts, done, per, labels, lab2f, R):
    """The preliminary count of PROTOCOL.md, and the control of the headings."""
    rm.AGENT, rm.KEYS = agent, (agent, "identity")      # agent_text reads them
    texts = {}
    heading_diff = []
    for s, v in contexts.items():
        for c in v["contexts"]:
            split = json.loads(c["message"])
            texts[(s, c["ctx"])] = rm.agent_text(split)
            if not texts[(s, c["ctx"])].startswith(f"{agent.upper()}:\n"):
                fail(f"{folder}: the text of {s} ctx {c['ctx']} is not that of {agent}")
            for f in per:
                vals = F.annotated_values(labels[s], f["id"], lab2f)
                a = F.covered(texts[(s, c["ctx"])], vals, f["type"])
                b = F.covered(raw_text(split, agent), vals, f["type"])
                if a != b:
                    heading_diff.append((s, c["ctx"], f["id"], a, b))
    missing = [(s, c["ctx"], r) for s, v in contexts.items() for c in v["contexts"] for r in range(1, R + 1)
               if (s, c["ctx"], r) not in done]
    if missing:
        fail(f"{folder}: {len(missing)} answers missing, e.g. {missing[:3]}")
    strata = defaultdict(list)          # stratum -> [(report, field id, k, p(covered))]
    fxs = {}                            # (report, field id) -> f of every context, annotated pairs only
    for s in sorted(contexts):
        cs = contexts[s]["contexts"]
        for f in per:
            vals = F.annotated_values(labels[s], f["id"], lab2f)
            if not vals:
                strata["not annotated"].append((s, f["id"], len(cs), None))
                continue
            fx = [F.covered(texts[(s, c["ctx"])], vals, f["type"]) for c in cs]
            fxs[(s, f["id"])] = fx
            pc =sum(c["weight"] for c, x in zip(cs, fx) if x)
            if len(cs) == 1:
                key = "one context"
            elif all(fx):
                key = "f constant covered"
            elif not any(fx):
                key = "f constant not covered"
            else:
                key = "f variable"
            strata[key].append((s, f["id"], len(cs), pc))
    return strata, heading_diff, fxs


def print_count(folder, agent, role, contexts, per, strata, heading_diff):
    n_rep = len(contexts)
    n_ctx = sum(len(v["contexts"]) for v in contexts.values())
    ann = sum(len(strata[k]) for k in ("one context", "f constant covered", "f constant not covered", "f variable"))
    print(f"\n## {folder} ({agent}, {role})\n")
    print(f"Reports {n_rep}, texts {n_ctx}, answers {n_ctx * 10}; fields {len(per)}; report x field pairs "
          f"{n_rep * len(per)}: annotated {ann}, not annotated {len(strata['not annotated'])} (left out).\n")
    print("| Annotated pairs | Pairs | Reports | Contexts per pair (mean) |\n|---|---|---|---|")
    for k in ("one context", "f constant covered", "f constant not covered", "f variable"):
        p = strata[k]
        mk = f"{sum(x[2] for x in p) / len(p):.2f}" if p else ""
        print(f"| {k} | {len(p)} | {len({x[0] for x in p})} | {mk} |")
    print(f"\nHeadings: contexts x annotated fields where f on the received text (with headings) differs from f on the "
          f"sections joined by a new line: {len(heading_diff)}.")
    for d in heading_diff:
        print(f"    {d[0][:8]} ctx {d[1]} {d[2]}: received {d[3]}, joined {d[4]}")
    v = strata["f variable"]
    print("\nPairs with f variable, per field:\n")
    print("| Field | Annotated pairs with more than one context | f variable | Reports | Contexts (mean) | "
          "p(covered) (mean) |\n|---|---|---|---|---|---|")
    for f in per:
        more = sum(1 for k in ("f constant covered", "f constant not covered", "f variable")
                   for x in strata[k] if x[1] == f["id"])
        vf = [x for x in v if x[1] == f["id"]]
        mk = f"{sum(x[2] for x in vf) / len(vf):.2f}" if vf else ""
        mp = f"{sum(x[3] for x in vf) / len(vf):.3f}" if vf else ""
        print(f"| {f['id']} | {more} | {len(vf)} | {len({x[0] for x in vf})} | {mk} | {mp} |")
    print("\nList of the pairs with f variable: report, field, contexts, p(covered).\n")
    for s, fid, k, pc in v:
        print(f"    {s[:8]}  {fid:30s} {k:2d}  {pc:.1f}")


# ---------------------------------------------------------------- measures (step 2, approved 14 December 2026)

SHUFFLES = 1000
SHUFFLE_SEED = 20261214
EPS = 1e-12
STRATA = ("f variable", "f constant covered", "f constant not covered")


def measure_pairs(contexts, done, per, strata, fxs, R, rnd):
    """For every annotated pair with more than one context, in the order report, field: I(Y;X), I(Y;f(X)), H(f) and
    the shuffles (the same permutation for both measures). One violation of the inequality stops the script."""
    order = {f["id"]: i for i, f in enumerate(per)}
    fid = {f["id"]: f for f in per}
    stratum = {(x[0], x[1]): k for k in STRATA for x in strata[k]}
    rows = []
    for s, field in sorted(stratum, key=lambda p: (p[0], order[p[1]])):
        cs = contexts[s]["contexts"]
        w = [c["weight"] for c in cs]
        f = fxs[(s, field)]
        g = [[run.value(fid[field], done[(s, c["ctx"], r)][field]) for r in range(1, R + 1)] for c in cs]
        ix, iff = F.mi_x(g, w), F.mi_f(g, w, f)
        if iff > ix + EPS:
            fail(f"{s} {field}: I(Y;f(X)) {iff} > I(Y;X) {ix}")
        sx = sf = sd = 0.0
        ge_x = ge_f = 0
        for _ in range(SHUFFLES):
            sg = F.shuffle_groups(g, rnd)
            a, b = F.mi_x(sg, w), F.mi_f(sg, w, f)
            if b > a + EPS:
                fail(f"{s} {field}: shuffled I(Y;f(X)) {b} > I(Y;X) {a}")
            sx, sf, sd = sx + a, sf + b, sd + (a - b)
            ge_x += a >= ix - EPS
            ge_f += b >= iff - EPS
        rows.append({"s": s, "field": field, "stratum": stratum[(s, field)], "k": len(cs),
                     "pc": sum(c["weight"] for c, x in zip(cs, f) if x), "ix": ix, "if": iff, "d": ix - iff,
                     "hf": F.h_f(w, f), "sx": sx / SHUFFLES, "sf": sf / SHUFFLES, "sd": sd / SHUFFLES,
                     "px": ge_x / SHUFFLES, "pf": ge_f / SHUFFLES})
    return rows


def f3(x):
    return "" if x != x else f"{x:.3f}"


def pct(a, b):
    """a / b as a percentage; empty when b is zero up to rounding (I(Y;X) = 0 on every pair of the group)."""
    return "" if abs(b) < EPS * 1000 else f"{100 * a / b:.1f}%"


def print_measures(folder, agent, role, rows, per, n_one):
    print(f"\n## {folder} ({agent}, {role})\n")
    print(f"Annotated pairs with more than one context: {len(rows)} in {len({r['s'] for r in rows})} reports "
          f"(annotated pairs with one context, I = 0 by construction, left out: {n_one}). Shuffles: {SHUFFLES} per pair, "
          f"seed {SHUFFLE_SEED}, the same permutation for I(Y;X) and I(Y;f(X)).\n")
    tot_x = sum(r["ix"] for r in rows)
    tot_s = sum(r["sx"] for r in rows)
    print("### Where the observed I(Y;X) lies\n")
    print("Sum of I(Y;X) over the pairs of a group, as a share of the sum over all the pairs; beside it the same share "
          "for the mean of the shuffles (the empirical reference with no association between context and answer).\n")
    print("| Group | Pairs | Reports | Sum I(Y;X) | Share | Sum I(Y;X) shuffled | Share shuffled |\n"
          "|---|---|---|---|---|---|---|")
    for k in STRATA + ("all",):
        rs = [r for r in rows if k == "all" or r["stratum"] == k]
        sx, ss = sum(r["ix"] for r in rs), sum(r["sx"] for r in rs)
        print(f"| {k} | {len(rs)} | {len({r['s'] for r in rs})} | {f3(sx)} | "
              f"{pct(sx, tot_x)} | {f3(ss)} | "
              f"{pct(ss, tot_s)} |")
    print("\n### Pooled over the pairs (means)\n")
    print("On the constant groups I(Y;f(X)) = 0 and Δ = I(Y;X) by construction. Share kept: sum I(Y;f(X)) / sum "
          "I(Y;X).\n")
    print("| Group | Pairs | I(Y;X) | shuffled | I(Y;f(X)) | shuffled | Δ | shuffled | Share kept | Share kept, "
          "shuffled | H(f) |\n|---|---|---|---|---|---|---|---|---|---|---|")
    for k in STRATA + ("all",):
        rs = [r for r in rows if k == "all" or r["stratum"] == k]
        if not rs:
            print(f"| {k} | 0 | | | | | | | | | |")
            continue
        m = lambda key: sum(r[key] for r in rs) / len(rs)
        sx, sf, ssx, ssf = (sum(r[key] for r in rs) for key in ("ix", "if", "sx", "sf"))
        print(f"| {k} | {len(rs)} | {f3(m('ix'))} | {f3(m('sx'))} | {f3(m('if'))} | {f3(m('sf'))} | {f3(m('d'))} | "
              f"{f3(m('sd'))} | {pct(sf, sx)} | "
              f"{pct(ssf, ssx)} | {f3(m('hf'))} |")
    print("\n### Per report (mean over its pairs of the group), then mean over the reports\n")
    print("95% bootstrap interval over the reports (4,000 resamples, seed 0), I(Y;X), I(Y;f(X)) and Δ of a report "
          "resampled together. Descriptive, no test.\n")
    print("| Group | Reports | I(Y;X) [95% CI] | I(Y;f(X)) [95% CI] | Δ [95% CI] |\n|---|---|---|---|---|")
    for k in STRATA + ("all",):
        rs = [r for r in rows if k == "all" or r["stratum"] == k]
        by = defaultdict(list)
        for r in rs:
            by[r["s"]].append(r)
        cols = [[sum(r[key] for r in v) / len(v) for v in (by[s] for s in sorted(by))] for key in ("ix", "if", "d")]
        if not by:
            print(f"| {k} | 0 | | | |")
            continue
        ci = F.paired_bootstrap(cols)
        cell = lambda c, i: f"{f3(sum(c) / len(c))} [{f3(i[0])}, {f3(i[1])}]"
        print(f"| {k} | {len(by)} | {cell(cols[0], ci[0])} | {cell(cols[1], ci[1])} | {cell(cols[2], ci[2])} |")
    print("\n### Per field, pairs with f variable\n")
    print("| Field | Pairs | Reports | I(Y;X) | shuffled | I(Y;f(X)) | shuffled | Share kept |\n"
          "|---|---|---|---|---|---|---|---|")
    for f in per:
        rs = [r for r in rows if r["stratum"] == "f variable" and r["field"] == f["id"]]
        if not rs:
            print(f"| {f['id']} | 0 | 0 | | | | | |")
            continue
        m = lambda key: sum(r[key] for r in rs) / len(rs)
        sx, sf = sum(r["ix"] for r in rs), sum(r["if"] for r in rs)
        print(f"| {f['id']} | {len(rs)} | {len({r['s'] for r in rs})} | {f3(m('ix'))} | {f3(m('sx'))} | "
              f"{f3(m('if'))} | {f3(m('sf'))} | {pct(sf, sx)} |")
    print("\n### Pairs with f variable\n")
    print("Share ≥: share of the shuffles with a value at least as large as the real one (descriptive).\n")
    print("| Report | Field | Contexts | p(covered) | I(Y;X) | shuffled | share ≥ | I(Y;f(X)) | shuffled | share ≥ | "
          "H(f) |\n|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        if r["stratum"] == "f variable":
            print(f"| {r['s'][:8]} | {r['field']} | {r['k']} | {r['pc']:.1f} | {f3(r['ix'])} | {f3(r['sx'])} | "
                  f"{r['px']:.3f} | {f3(r['if'])} | {f3(r['sf'])} | {r['pf']:.3f} | {f3(r['hf'])} |")


# ----------------------------------------------------------------


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--count", action="store_true", help="the controls and the preliminary count (step 1)")
    args = ap.parse_args()
    before = md5s()
    cfg = rm.load_config()
    groups, fields = rm.load_fields()
    R = cfg["repetitions"]
    labels = labels_by_report()
    lab2f = {f["label"]: f for f in fields}
    print("# context-features: controls and preliminary count\n" if args.count else
          "# context-features: controls, preliminary count and measures\n")
    print(f"Files read: {len(before)}, md5 of the list {digest(before)}.\n")

    print("## Control: the coverage criterion gives again benchmark-3/empties_fixed_out.txt\n")
    print("\n".join(check_criterion(cfg, fields, labels, lab2f)))

    results = []
    print("\n## Controls of reproduction of multi-input-test\n")
    for folder, model, agent, name, compare, role in RUNS:
        rm.AGENT, rm.KEYS = agent, (agent, "identity")
        per = [f for f in fields if f["group"] == agent]
        out = MI / "results" / folder
        saved = json.loads((out / "contexts.json").read_text(encoding="utf-8"))
        if rm.build_contexts(model, R, check=True) != saved:
            fail(f"{folder}: the texts rebuilt from the answers of split differ from contexts.json")
        captured = {}
        same = rebuild_report(cfg, fields, R, folder, model, name, compare, captured)
        if not same:
            fail(f"{folder}: {name} rebuilt is not byte-identical to the saved one")
        complete, res = captured[str(out)]
        done = rm.read_done(out)
        worst, n = 0.0, 0
        for s in complete:
            cs = saved[s]["contexts"]
            w = [c["weight"] for c in cs]
            for i, f in enumerate(per):
                g = [[run.value(f, done[(s, c["ctx"], r)][f["id"]]) for r in range(1, R + 1)] for c in cs]
                worst = max(worst, abs(F.mi_x(g, w) - res[s]["fields"][i]["mi"]))
                n += 1
        if worst > 1e-12:
            fail(f"{folder}: I(Y;X) differs from run_multi.measures by {worst}")
        print(f"- {folder}: contexts.json rebuilt from benchmark 3 and section.py, equal; {name} rebuilt in memory, "
              f"byte-identical; I(Y;X) of {n} report x field pairs equal to run_multi.measures "
              f"(largest difference {worst:.1e}).")
        results.append((folder, agent, role, saved, done, per))
    if json.loads((MI / "results" / "haiku-5.5-cloud" / "contexts.json").read_text(encoding="utf-8")) != \
            json.loads((MI / "results" / "haiku-5.5-cloud-random" / "contexts.json").read_text(encoding="utf-8")):
        fail("the secondary run has not the texts of haiku-5.5-cloud-random")
    print("- haiku-5.5-cloud (secondary) has the same texts and weights as haiku-5.5-cloud-random: its count is the same "
          "by construction and is not repeated.")

    print("\n# Preliminary count\n")
    print("Annotated: the field has at least one annotated value with words in the report. f = coverage criterion of "
          "the paper (Section 3.2) on the text the agent received, headings included.")
    counted = []
    for folder, agent, role, saved, done, per in results:
        strata, hd, fxs = count(folder, agent, saved, done, per, labels, lab2f, R)
        counted.append((folder, agent, role, saved, done, per, strata, fxs))
        if role == "main":
            print_count(folder, agent, role, saved, per, strata, hd)

    if not args.count:
        print("\n# Measures\n")
        print("I(Y;X) and I(Y;f(X)) plug-in, no Miller-Madow correction; the contexts of a class of f aggregated with "
              "their weights p(x). Δ = I(Y;X) − I(Y;f(X)). Inequality I(Y;f(X)) ≤ I(Y;X) checked on every pair and "
              "every shuffle. The difference is not an effect of coverage (PROTOCOL.md). The secondary run is a "
              "sensitivity analysis on other answers to the same contexts, never pooled with the main runs.")
        rnd = random.Random(SHUFFLE_SEED)       # one stream: runs in the order of RUNS, then report, then field
        for folder, agent, role, saved, done, per, strata, fxs in counted:
            rows = measure_pairs(saved, done, per, strata, fxs, R, rnd)
            print_measures(folder, agent, role, rows, per, len(strata["one context"]))
        print("\nInequality I(Y;f(X)) ≤ I(Y;X): no violation on any pair or shuffle.")

    after = md5s()
    if after != before:
        fail(f"files read changed during the run: {sorted(k for k in after if after.get(k) != before.get(k))}")
    print(f"\nmd5 of the {len(after)} files read: the same before and after.")


if __name__ == "__main__":
    main()

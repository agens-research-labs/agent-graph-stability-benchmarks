#!/usr/bin/env python3
"""Does the precision of the current method depend on the text of reference? (10 December 2026, third review)

The current method measures the own instability of an agent on the text of repetition 1 of the graph (split_fixed).
This script repeats the comparison current method against all inputs with the text of every other repetition as
reference, and with a repetition drawn at random for every report, on the answers already saved by run_multi.py.
Model-free. Rules in README.md, section "The text of reference".

    python3 reference_text.py > reference_text_out.txt
"""
import importlib.util
import json
import random
import re
import sys
from operator import mul
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("run_multi", HERE / "run_multi.py")
rm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rm)
run = rm.run

RUNS = [("gemma4-31b-cloud-random", "people"), ("haiku-5.5-cloud", "people"),
        ("haiku-5.5-cloud-random", "people"), ("haiku-5.5-cloud-finances-random", "finances")]
DRAWS = 1000
DRAW_SEED = 20261210
B = 4000            # resamples of run.bootstrap


def boot_indices(n):
    """The indices run.bootstrap draws for a list of length n: random.choice takes seq[_randbelow(len(seq))], so they
    depend only on n. Kept as counts per index, so that a resample mean is a dot product."""
    rnd = random.Random(0)
    out = []
    for _ in range(B):
        c = [0] * n
        for _ in range(n):
            c[rnd.choice(range(n))] += 1
        out.append(c)
    return out


BOOT = {}


def fast_ci(xs):
    """The same interval as run.bootstrap(xs) (checked on repetition 1 against it)."""
    n = len(xs)
    if n not in BOOT:
        BOOT[n] = boot_indices(n)
    ms = sorted(sum(map(mul, c, xs)) / n for c in BOOT[n])
    return ms[int(0.025 * B)], ms[int(0.975 * B) - 1]


def per_text(contexts, done, per, R):
    """For every complete report: the own instability on every text (mean over the fields, Miller-Madow), the text of
    every repetition of the graph, and all inputs (the weighted mean, as measure_sample computes it)."""
    res = {}
    for s, v in contexts.items():
        if not all((s, c["ctx"], r) in done for c in v["contexts"] for r in range(1, R + 1)):
            continue
        weights = [c["weight"] for c in v["contexts"]]
        mm = [[run.entropy([run.value(f, done[(s, c["ctx"], r)][f["id"]]) for r in range(1, R + 1)])
               for c in v["contexts"]] for f in per]
        own = [sum(m[i] for m in mm) / len(mm) for i in range(len(weights))]
        own_all = sum(sum(w * e for w, e in zip(weights, m)) for m in mm) / len(mm)
        of_rep = {}
        for i, c in enumerate(v["contexts"]):
            for g in c["reps"]:
                if g in of_rep:
                    sys.exit(f"{s}: repetition {g} has two texts")
                of_rep[g] = i
        if sorted(of_rep) != list(range(1, R + 1)):
            sys.exit(f"{s}: the repetitions of the graph are {sorted(of_rep)}")
        if of_rep[v["base_rep"]] != v["base_ctx"]:
            sys.exit(f"{s}: base_ctx is not the text of base_rep")
        res[s] = {"own": own, "all": own_all, "of_rep": of_rep, "k": len(weights), "base_rep": v["base_rep"]}
    return res


def row(label, a, b):
    """The row of report.md, with run_multi.sign_compare."""
    ma, mb, md, lo, hi, pos, neg, p = rm.sign_compare(a, b)
    return f"| {label} | {len(a)} | {run.f3(ma)} | {run.f3(mb)} | {run.f3(md)} | [{run.f3(lo)}, {run.f3(hi)}] | " \
           f"{pos}/{neg} | {p:.3g} |"


def q(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(p * len(xs)))]


def main():
    cfg = rm.load_config()
    groups, fields = rm.load_fields()
    R = cfg["repetitions"]
    T = rm.THRESHOLD
    inside = lambda lo, hi: -T <= lo and hi <= T
    print(f"# The text of reference (README, \"The text of reference\"). Threshold ±{T} bits on all reports.\n")
    for name, agent in RUNS:
        out = HERE / "results" / name
        contexts = json.loads((out / "contexts.json").read_text(encoding="utf-8"))
        per = [f for f in fields if f["group"] == agent]
        res = per_text(contexts, rm.read_done(out), per, R)
        reports = sorted(res)
        many = [s for s in reports if res[s]["k"] > 1]
        print(f"## {name}, agent {agent}\n")
        print(f"Reports complete: {len(reports)}; with more than one text: {len(many)}; repetition of split_fixed: "
              f"{sorted({res[s]['base_rep'] for s in reports})}.\n")

        # 1. control: repetition 1 gives again the rows of report.md
        report = (out / "report.md").read_text(encoding="utf-8")
        for label, used in (("all reports", reports), ("reports with more than one text", many)):
            a = [res[s]["own"][res[s]["of_rep"][1]] for s in used]
            b = [res[s]["all"] for s in used]
            line = row(label, a, b)
            if line not in report.splitlines():
                sys.exit(f"{name}: control failed, the row\n{line}\nis not in report.md")
            d = [x - y for x, y in zip(a, b)]
            if max(abs(x - y) for x, y in zip(fast_ci(d), run.bootstrap(d))) > 1e-12:   # sums in another order
                sys.exit(f"{name}: the fast interval differs from run.bootstrap: {fast_ci(d)} {run.bootstrap(d)}")
        print("Control: with repetition 1 the two rows of report.md are given again, and the fast interval equals "
              "run.bootstrap: passed.\n")

        # 2. every repetition as reference
        print("### Every repetition of the graph as reference (the same for every report)\n")
        print("| Reference | Current, all | All inputs, all | Current − all inputs, all reports | 95% CI | "
              "Above / below | p (signs) | Within ±0.022 | Mean abs | Current − all inputs, more than one text | "
              "95% CI | Mean abs |")
        print("|---|---|---|---|---|---|---|---|---|---|---|---|")
        diffs_all, diffs_many = [], []
        for g in range(1, R + 1):
            cols = []
            for used in (reports, many):
                a = [res[s]["own"][res[s]["of_rep"][g]] for s in used]
                b = [res[s]["all"] for s in used]
                ma, mb, md, lo, hi, pos, neg, p = rm.sign_compare(a, b)
                absd = run.mean([abs(x - y) for x, y in zip(a, b)])
                cols.append((ma, mb, md, lo, hi, pos, neg, p, absd))
            (ma, mb, md, lo, hi, pos, neg, p, absd), (_, _, md2, lo2, hi2, _, _, _, absd2) = cols
            diffs_all.append(md)
            diffs_many.append(md2)
            print(f"| repetition {g}{' (split_fixed)' if g == 1 else ''} | {run.f3(ma)} | {run.f3(mb)} | "
                  f"{run.f3(md)} | [{run.f3(lo)}, {run.f3(hi)}] | {pos}/{neg} | {p:.3g} | "
                  f"{'yes' if inside(lo, hi) else 'NO'} | {run.f3(absd)} | {run.f3(md2)} | "
                  f"[{run.f3(lo2)}, {run.f3(hi2)}] | {run.f3(absd2)} |")
        print(f"\nMean of the ten differences: {run.f3(run.mean(diffs_all))} (all reports), "
              f"{run.f3(run.mean(diffs_many))} (more than one text); zero by construction.\n")

        # 3. a repetition at random for every report
        rnd = random.Random(DRAW_SEED)
        stats = {"all reports": ([], 0), "reports with more than one text": ([], 0)}
        for _ in range(DRAWS):
            pick = {s: rnd.randint(1, R) for s in reports}
            for label, used in (("all reports", reports), ("reports with more than one text", many)):
                d = [res[s]["own"][res[s]["of_rep"][pick[s]]] - res[s]["all"] for s in used]
                lo, hi = fast_ci(d)
                ms, n_in = stats[label]
                ms.append(sum(d) / len(d))
                stats[label] = (ms, n_in + inside(lo, hi))
        print(f"### A repetition at random for every report ({DRAWS} draws, seed {DRAW_SEED})\n")
        print("| Reports | Mean difference: min | 2.5% | 50% | 97.5% | max | Draws with the CI within ±0.022 |")
        print("|---|---|---|---|---|---|---|")
        for label, (ms, n_in) in stats.items():
            print(f"| {label} | {run.f3(min(ms))} | {run.f3(q(ms, 0.025))} | {run.f3(q(ms, 0.5))} | "
                  f"{run.f3(q(ms, 0.975))} | {run.f3(max(ms))} | {n_in}/{DRAWS} ({100 * n_in / DRAWS:.1f}%) |")
        print()


if __name__ == "__main__":
    main()

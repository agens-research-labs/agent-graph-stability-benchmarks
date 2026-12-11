"""Model-free analysis of the clef pilot (results-clef/answers.jsonl): which lines change section between the
3 repetitions, how close their probabilities are, and whether a rule on the probabilities makes the text of each
section identical in the 3 repetitions. Writes clef_rules_out.txt; a rerun gives the same file.

    python3 clef_rules.py
"""
import collections
import importlib.util
import json
import statistics
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.argv = sys.argv[:1]
_spec = importlib.util.spec_from_file_location("pilot", HERE / "pilot.py")
p = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(p)

REPS = (1, 2, 3)
G = p.GROUPS


def main():
    docs = p.load_docs()
    pr, ch = collections.defaultdict(dict), collections.defaultdict(dict)
    for line in open(HERE / "results-clef" / "answers.jsonl", encoding="utf-8"):
        r = json.loads(line)
        pr[(r["doc"], r["n"])][r["rep"]] = r["probabilities"]
        ch[(r["doc"], r["n"])][r["rep"]] = r["choice"]
    out = []
    unstable = [k for k, v in ch.items() if len(set(v.values())) > 1]
    out.append(f"Lines: {len(ch)}. Lines whose section changes between the repetitions: {len(unstable)}, "
               f"of which labelled: {sum(1 for d, n in unstable if docs[d]['owner'].get(n))}")
    gaps = sorted(s[0] - s[1] for s in (sorted(pr[k][i].values(), reverse=True) for k in unstable for i in REPS))
    out.append(f"Those lines, gap between the first and second probability: median {statistics.median(gaps):.3f}, "
               f"90th percentile {gaps[int(len(gaps) * .9)]:.3f}, max {gaps[-1]:.3f}")
    spread = sorted(max(abs(pr[k][1][g] - pr[k][i][g]) for i in (2, 3) for g in G + ["none"]) for k in pr)
    out.append(f"All lines, largest change of a probability from repetition 1: median {statistics.median(spread):.4f}, "
               f"90th percentile {spread[int(len(spread) * .9)]:.4f}, max {spread[-1]:.3f}")
    out.append("")
    nl = sum(len(docs[d]["lines"]) for d in p.DOCS)

    def evaluate(name, assign):
        same = moving = passed = labok = labtot = found = ftot = 0
        for d in p.DOCS:
            keys = [k for k in pr if k[0] == d]
            for g in G:
                sets = [frozenset(n for (_, n) in keys if g in assign(pr[(d, n)][i])) for i in REPS]
                same += len(set(sets)) == 1
                moving += len(frozenset.union(*sets) - frozenset.intersection(*sets))
                passed += sum(len(s) for s in sets)
            for n in range(1, len(docs[d]["lines"]) + 1):
                gs = {p.GROUP_OF[f] for f in docs[d]["owner"].get(n, ())}
                if gs:
                    labtot += 1
                    labok += all(gs & assign(pr[(d, n)][i]) for i in REPS)
            for fid, ns in docs[d]["lab"].items():
                for i in REPS:
                    ftot += 1
                    found += any(p.GROUP_OF[fid] in assign(pr[(d, n)][i]) for n in ns)
        out.append(f"{name:12} sections identical in the 3 repetitions {same}/25, lines that change {moving}, "
                   f"labelled lines right in all repetitions {labok}/{labtot} ({100 * labok / labtot:.1f}%), "
                   f"fields found {100 * found / ftot:.1f}%, lines passed per repetition "
                   f"{100 * passed / 3 / nl:.1f}% of the report (a line can count more than once)")

    evaluate("most likely", lambda q: {max(q, key=q.get)} & set(G))
    for t in (0.5, 0.3, 0.2, 0.1, 0.05, 0.02):
        evaluate(f"p >= {t}", lambda q, t=t: {g for g in G if q[g] >= t})
    (HERE / "clef_rules_out.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()

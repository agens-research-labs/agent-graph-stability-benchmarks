"""Does an agent run with the fixed input receive the same text it received in the graph?

Model-free check on the saved logs of the real runs of benchmarks 1, 2 and 3 (folders benchmark-1-2/ and
benchmark-3/), read-only. In a fixed configuration every agent is run 10 times, alone, on the answer that its upstream
node gave in one repetition of the graph (base_rep, written in processed.csv). For each agent, the input tokens logged
by a-graph in every fixed repetition are compared with those of the same agent in the graph, in repetition base_rep.

Only Haiku gives a usable count: the Ollama service does not count the tokens it already holds in its cache, so for
gemma and gpt-oss the comparison is printed but says nothing.

The second count says how often the check actually picks out the repetition: in how many document x agent pairs the
count of the graph at base_rep differs from that of at least one other repetition of the graph. Where it does not,
the count of the fixed input would match any repetition.

Run from this folder: python3 fixed_input_tokens.py > out.txt
"""
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNS = (
    ("benchmark 1", ROOT / "benchmark-1-2/results/run_2026-11-25_13-50-47/benchmark_1", "graph", "graph_fixed"),
    ("benchmark 2", ROOT / "benchmark-1-2/results/run_2026-11-25_13-50-47/benchmark_2", "split", "split_fixed"),
    ("benchmark 3", ROOT / "benchmark-3/results/run_2026-12-01_12-17-56/benchmark_v4", "split", "split_fixed"),
)
HEAD = re.compile(r"^==== (\S+) rep (\d+) \| (\w+)")


def tokens(log):
    """(sample, rep) -> {node: input_tokens}, from the blocks with outcome ok; a later block replaces an earlier one."""
    out, cur = {}, None
    for line in log.read_text(encoding="utf-8").splitlines():
        m = HEAD.match(line)
        if m:
            cur = (m[1], int(m[2])) if m[3] == "ok" else None
            if cur:
                out[cur] = {}
            continue
        if cur and '"node.end"' in line:
            d = json.loads(line)
            out[cur][d["node"]] = d.get("input_tokens")
    return out


def base_reps(processed, fixed):
    reps = defaultdict(set)
    with open(processed, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["config"] == fixed and r["base_rep"]:
                reps[r["sample"]].add(int(r["base_rep"]))
    return reps


for name, folder, base, fixed in RUNS:
    print(f"== {name} ({base} against {fixed})")
    for mdir in sorted((folder / "observability").iterdir()):
        m = mdir.name
        tb, tf = tokens(mdir / f"{base}.log"), tokens(mdir / f"{fixed}.log")
        reps = base_reps(folder / "output" / m / "processed.csv", fixed)
        bad_base = sorted(s for s, v in reps.items() if len(v) != 1)
        same = defaultdict(int)
        diff = defaultdict(int)
        pairs_all_same = set()
        pairs_some_diff = set()
        no_base = 0
        for (s, rep), nodes in tf.items():
            if s not in reps or len(reps[s]) != 1 or (s, next(iter(reps[s]))) not in tb:
                no_base += 1
                continue
            g = tb[(s, next(iter(reps[s])))]
            for node, t in nodes.items():
                if node not in g:
                    no_base += 1
                    continue
                if g[node] == t:
                    same[node] += 1
                else:
                    diff[node] += 1
                    pairs_some_diff.add((s, node))
                pairs_all_same.add((s, node))
        pairs_all_same -= pairs_some_diff
        nodes = sorted(set(same) | set(diff))
        print(f"  {m}")
        print(f"    fixed repetitions with the same input tokens as the graph: {sum(same.values())}, "
              f"different: {sum(diff.values())}, without a base to compare: {no_base}, "
              f"samples with more than one base_rep: {len(bad_base)}")
        print("    per agent (same, different): " + ", ".join(f"{n} {same[n]}/{diff[n]}" for n in nodes))
        print(f"    document x agent pairs with the same count in every fixed repetition: {len(pairs_all_same)} "
              f"of {len(pairs_all_same) + len(pairs_some_diff)}")
        picked = total = 0
        for s, v in reps.items():
            if len(v) != 1:
                continue
            for n in nodes:
                vals = [x[n] for (smp, _), x in tb.items() if smp == s and n in x]
                b = tb.get((s, next(iter(v))), {}).get(n)
                total += 1
                if b is not None and vals.count(b) < len(vals):
                    picked += 1
        print(f"    pairs where the count of the graph at base_rep differs from another repetition of the graph: "
              f"{picked} of {total}")

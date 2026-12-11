"""Benchmark v4: the single node against split_fixed, the five agents run 10 times on the same answer of split.

In split_fixed every agent receives the same text in all the repetitions. The comparison tells whether a graph of
specialized agents, each with a text that does not change, is more stable than one node that extracts all the fields.
It was decided after the run, on the answers already saved: no model is called.

Measures of the benchmark (run.py, read-only, through run_v4.py): mean entropy of the 26 short fields per sample, on
the samples complete in both configurations; difference = single minus split_fixed (positive when split_fixed is more
stable); 95% interval with bootstrap over the samples; exact sign test over the samples. One comparison per model, so
the p-value is not corrected. Also the share of the values of the short fields left empty.

Usage: python3 single_vs_fixed.py   (writes single_vs_fixed.txt next to this script)
"""
import importlib.util
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("run_v4", HERE / "run_v4.py")
v4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v4)
run = v4.run

cfg = v4.load_config()
groups, fields = v4.load_fields()
samples = run.load_samples(cfg)
run_dir = HERE / json.loads((HERE / "progress.json").read_text(encoding="utf-8"))["run"]
R = cfg["repetitions"]
short = [f for f in fields if f["type"] != "long_text"]

out = [f"Results: {run_dir.relative_to(HERE)}",
       "Mean entropy of the 26 short fields. Difference = single minus split_fixed: positive when split_fixed is more "
       "stable. p: exact sign test over the samples, not corrected (one comparison per model).", "",
       "| Model | Samples | single | split_fixed | Difference | 95% CI | Samples more / less stable in split_fixed "
       "| p (signs) | Empty single | Empty split_fixed |", "|---|---|---|---|---|---|---|---|---|---|"]
for m in v4.MODELS:
    st, processed, fails = run.state_of(m, run_dir, samples, cfg, groups)
    ans = defaultdict(dict)
    for config in ("single", "split_fixed"):
        for (x, r), rec in run.read_answers(run_dir, m, config, processed).items():
            ans[(x, config)][r] = rec["answers"]

    def vals(x, config, f):
        node = "single" if config == "single" else f["group"]
        return [run.value(f, a[node][f["id"]]) for _, a in sorted(ans[(x, config)].items())]

    used = [x["id"] for x in samples if all(len(ans.get((x["id"], c), {})) == R for c in ("single", "split_fixed"))]
    mean_h = lambda s, c: run.mean([run.entropy(vals(s, c, f)) for f in short])
    xa = [mean_h(s, "single") for s in used]
    xb = [mean_h(s, "split_fixed") for s in used]
    d = [p - q for p, q in zip(xa, xb)]
    lo, hi = run.bootstrap(d)

    def empty(c):
        v = [y for x in used for f in short for y in vals(x, c, f)]
        return 100 * sum(y == "" for y in v) / len(v)

    out.append(f"| {m} | {len(used)} | {run.f3(run.mean(xa))} | {run.f3(run.mean(xb))} | {run.f3(run.mean(d))} | "
               f"[{run.f3(lo)}, {run.f3(hi)}] | {sum(v > 1e-12 for v in d)}/{sum(v < -1e-12 for v in d)} | "
               f"{run.sign_test(d):.3g} | {empty('single'):.1f}% | {empty('split_fixed'):.1f}% |")

text = "\n".join(out) + "\n"
(HERE / "single_vs_fixed.txt").write_text(text, encoding="utf-8")
print(text, end="")

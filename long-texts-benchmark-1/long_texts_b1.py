"""Model-free check on the two long texts of benchmark 1 (5 December 2026): is the graph more stable than the single
node on a long text only because it leaves it empty more often? The same check as benchmark-4/long_texts.py, on the
run of 25 November 2026 (benchmark-1-2/, read-only), single against graph, all three models.
Run: python3 long_texts_b1.py > long_texts_b1_out.txt
"""
import importlib.util, json, re, sys
from collections import defaultdict
from pathlib import Path

B = Path(__file__).resolve().parent.parent / "benchmark-1-2"
spec = importlib.util.spec_from_file_location("run", B / "run.py")
run = importlib.util.module_from_spec(spec); sys.argv = ["x"]; spec.loader.exec_module(run)

cfg = run.load_config(); groups, fields = run.load_fields()
long = [f for f in fields if f["type"] == "long_text"]
samples = run.load_samples(cfg)
pr = json.loads((B / "benchmark_progress.json").read_text())
run_dir = B / pr["run"]
R = cfg["repetitions"]
empty = lambda t: not re.findall(r"\w+", (t or "").lower())

for stp in pr["models"]:
    m = stp["id"]
    st, processed, fails = run.state_of(m, run_dir, samples, cfg, groups)
    ans = defaultdict(dict)
    for config in ("single", "graph"):
        for (x, r), rec in run.read_answers(run_dir, m, config, processed).items():
            ans[(x, config)][r] = rec["answers"]
    raw = lambda x, c, f: [a["single" if c == "single" else f["group"]][f["id"]] for _, a in sorted(ans[(x, c)].items())]
    print(f"\n===== {m}")
    g = "graph"
    for f in long:
        used = [s["id"] for s in samples if all(len(ans.get((s["id"], c), {})) == R for c in ("single", g))]
        ts = {x: raw(x, "single", f) for x in used}
        tg = {x: raw(x, g, f) for x in used}
        es = sum(empty(t) for x in used for t in ts[x]) / (R * len(used))
        eg = sum(empty(t) for x in used for t in tg[x]) / (R * len(used))
        print(f"--- single vs {g}, {f['id']}: reports {len(used)}, empty answers single {100*es:.1f}%, graph {100*eg:.1f}%")
        cls = {x: "some empty" if any(empty(t) for t in ts[x] + tg[x]) else "never empty" for x in used}
        d_all = {x: run.dispersion(ts[x]) - run.dispersion(tg[x]) for x in used}
        tot = sum(d_all.values())
        for c in ("never empty", "some empty"):
            xs = [x for x in used if cls[x] == c]
            share = 100 * sum(d_all[x] for x in xs) / tot if tot else float("nan")
            print(f"  {c:11s} reports {len(xs):3d} | dispersion single {run.mean([run.dispersion(ts[x]) for x in xs]):.3f}"
                  f" graph {run.mean([run.dispersion(tg[x]) for x in xs]):.3f} | share of the difference {share:.1f}%")
        xs = [x for x in used if cls[x] == "never empty"]
        d = [d_all[x] for x in xs]
        lo, hi = run.bootstrap(d)
        print(f"  never empty, per report: diff {run.mean(d):.3f} [{lo:.3f}, {hi:.3f}]  more/less stable in the graph "
              f"{sum(v > 1e-12 for v in d)}/{sum(v < -1e-12 for v in d)}  p signs {run.sign_test(d):.3g}")

"""Model-free check on the two long texts of benchmark-4 (5 December 2026): is a graph more stable than the single node
on a long text only because it leaves it empty more often?
Reads the saved answers of the run in progress.json. For every model, graph and long text:
  - the share of empty answers (no word) in the single node and in the graph;
  - the reports put in two classes: "never empty" (all the repetitions of both configurations have some text) and
    "some empty" (at least one empty answer in one of the two); for each class, the mean dispersion (1 - ROUGE-L,
    as in the report) of the single node and of the graph, and the share of the difference single minus graph, summed
    over the reports, that comes from it;
  - on the "never empty" reports only, the same bootstrap interval and sign test as the report (not corrected).
An empty answer against a non-empty one has dispersion 1, two empty answers have dispersion 0.
Run: python3 long_texts.py > long_texts_out.txt
"""
import importlib.util, json, re, sys
from collections import defaultdict
from pathlib import Path

RG = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("run_rules", RG / "run_rules.py")
rr = importlib.util.module_from_spec(spec); sys.argv = ["x"]; spec.loader.exec_module(rr)
run = rr.run

cfg = rr.load_config(); groups, fields = rr.load_fields()
long = [f for f in fields if f["type"] == "long_text"]
samples = run.load_samples(cfg)
pr = json.loads((RG / "progress.json").read_text())
run_dir = RG / pr["run"]
R = cfg["repetitions"]
empty = lambda t: not re.findall(r"\w+", (t or "").lower())

for stp in pr["models"]:
    m = stp["id"]
    st, processed, fails = run.state_of(m, run_dir, samples, cfg, groups)
    ans = defaultdict(dict)
    for config in run.CONFIGS:
        for (x, r), rec in run.read_answers(run_dir, m, config, processed).items():
            ans[(x, config)][r] = rec["answers"]
    raw = lambda x, c, f: [a[rr.node_of(c, f)][f["id"]] for _, a in sorted(ans[(x, c)].items())]
    print(f"\n===== {m}")
    for g in rr.GRAPHS:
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

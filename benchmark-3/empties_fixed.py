"""Benchmark v4: check on the empty values of split_fixed against the single node, as benchmark-4/empties.py does for
the graph of the rules. Model-free: reads the saved answers of benchmark v4 (1 December 2026).

In split_fixed every agent reads, in all its 10 repetitions, its section of one answer of split (the repetition base_rep
of split.jsonl), and people and finances also the section identity, as section.py gives them. Classes of report x
short field:
  covered    = the labelled value is in the text the agent reads (single-value fields: any labelled value;
               list fields: all of them), with the same matching as benchmark-4/empties.py
  missed     = labelled, not in the agent's text
  unlabelled = no labelled value in the report
For every class: share of empty values and mean entropy, single against split_fixed. Then, on the covered pairs only,
the mean entropy per sample with the bootstrap interval and the sign test of the benchmark (not corrected).
Reports: those complete in both configurations, as single_vs_fixed.py. Written 4 December 2026, after the run.
Usage: python3 empties_fixed.py > empties_fixed_out.txt
"""
import importlib.util, json, re, sys, csv
from collections import defaultdict
from pathlib import Path

B = Path(__file__).resolve().parent.parent
V4 = B / "benchmark-3"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("run_v4", V4 / "run_v4.py")
v4 = importlib.util.module_from_spec(spec); sys.argv = [sys.argv[0]]; spec.loader.exec_module(v4)
run = v4.run
csv.field_size_limit(sys.maxsize)

cfg = v4.load_config(); groups, fields = v4.load_fields()
samples = run.load_samples(cfg)
run_dir = V4 / json.loads((V4 / "progress.json").read_text(encoding="utf-8"))["run"]
R = cfg["repetitions"]
short = [f for f in fields if f["type"] != "long_text"]
lab2f = {f["label"]: f for f in fields}
rows = {Path(r["document_path"]).stem: r for r in csv.DictReader(open(B / "benchmark-1-2/data/test.csv", newline="", encoding="utf-8"))}
W = lambda s: " " + " ".join(re.findall(r"\w+", s.lower())) + " "
WITH_IDENTITY = ("people", "finances")

for m in v4.MODELS:
    st, processed, fails = run.state_of(m, run_dir, samples, cfg, groups)
    ans, base = defaultdict(dict), {}
    for config in ("single", "split_fixed"):
        for (x, r), rec in run.read_answers(run_dir, m, config, processed).items():
            ans[(x, config)][r] = rec["answers"]
            if config == "split_fixed":
                base.setdefault(x, set()).add(rec["base_rep"])
    split_recs = {}
    for l in open(run_dir / "benchmark_v4/output" / m / "split.jsonl", encoding="utf-8"):
        r = json.loads(l)
        split_recs[(r["sample"], r["rep"])] = r["answers"]["split"]
    used = [x["id"] for x in samples if all(len(ans.get((x["id"], c), {})) == R for c in ("single", "split_fixed"))]
    assert all(len(base[x]) == 1 for x in used), "more than one base repetition"

    def vals(x, c, f):
        node = "single" if c == "single" else f["group"]
        return [run.value(f, a[node][f["id"]]) for _, a in sorted(ans[(x, c)].items())]

    cls = {}
    for x in used:
        sp = split_recs[(x, next(iter(base[x])))]
        need = defaultdict(set)
        for l in json.loads(rows[x]["labels"]):
            f = lab2f.get(l["label"])
            if f and f["type"] != "long_text" and W(l["text"]).strip():
                need[f["id"]].add(W(l["text"]))
        for f in short:
            gr = f["group"]
            text = (sp.get(gr) or "") + ("\n" + (sp.get("identity") or "") if gr in WITH_IDENTITY else "")
            txt = W(text)
            vs = need.get(f["id"])
            if not vs:
                cls[(x, f["id"])] = "unlabelled"
            else:
                hit = [v in txt for v in vs]
                cls[(x, f["id"])] = "covered" if (all(hit) if f["type"] == "list" else any(hit)) else "missed"

    print(f"\n===== {m}: {len(used)} reports complete in single and split_fixed")
    print(f"{'class':11s} {'pairs':>5s} | {'empty single':>12s} {'empty fixed':>11s} | {'H single':>8s} {'H fixed':>8s}")
    summed = {}
    for c in ("covered", "missed", "unlabelled"):
        pairs = [(x, f) for x in used for f in short if cls[(x, f["id"])] == c]
        summed[c] = sum(run.entropy(vals(x, "single", f)) - run.entropy(vals(x, "split_fixed", f)) for x, f in pairs)
        es = [v for x, f in pairs for v in vals(x, "single", f)]
        eg = [v for x, f in pairs for v in vals(x, "split_fixed", f)]
        hs = run.mean([run.entropy(vals(x, "single", f)) for x, f in pairs])
        hg = run.mean([run.entropy(vals(x, "split_fixed", f)) for x, f in pairs])
        print(f"{c:11s} {len(pairs):5d} | {100*sum(v=='' for v in es)/len(es):11.1f}% {100*sum(v=='' for v in eg)/len(eg):10.1f}% | {hs:8.3f} {hg:8.3f}")
    tot = sum(summed.values())
    print("share of the difference single minus split_fixed, summed over all pairs: "
          + ", ".join(f"{c} {100 * v / tot:.1f}%" for c, v in summed.items()))
    xs, xg = [], []
    for x in used:
        fs = [f for f in short if cls[(x, f["id"])] == "covered"]
        if fs:
            xs.append(run.mean([run.entropy(vals(x, "single", f)) for f in fs]))
            xg.append(run.mean([run.entropy(vals(x, "split_fixed", f)) for f in fs]))
    d = [a - b for a, b in zip(xs, xg)]
    lo, hi = run.bootstrap(d)
    print(f"covered only, per report: reports {len(d)}  single {run.mean(xs):.3f}  split_fixed {run.mean(xg):.3f}  "
          f"diff {run.mean(d):.3f} [{lo:.3f}, {hi:.3f}]  more/less stable in split_fixed {sum(v>1e-12 for v in d)}/{sum(v<-1e-12 for v in d)}  "
          f"p signs {run.sign_test(d):.3g}")

"""Model-free check on the empty values of benchmark-4 (4 December 2026): is the graph more stable only because its agents lack the value?
Model-free: reads the saved answers. Classes of doc x short field, per graph:
  covered   = the labelled value is in the lines the agent receives (single-value fields: any labelled value;
              list fields: all of them)
  missed    = labelled, not in the agent's lines
  unlabelled = no labelled value in the report
For every class: share of empty values and mean entropy, single node against each graph. Then, on the covered pairs
only, the mean entropy per sample and the same bootstrap interval and sign test as the report (not corrected).
Run: python3 empties.py > empties_out.txt
"""
import importlib.util, json, re, sys, math, random
from collections import defaultdict
from pathlib import Path

RG = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("run_rules", RG / "run_rules.py")
rr = importlib.util.module_from_spec(spec); sys.argv = ["x"]; spec.loader.exec_module(rr)
run = rr.run
sys.path.insert(0, str(RG / "utilities")); import rules
sys.path.insert(0, str(rr.BENCH / "utilities")); from clean import clean
import csv
csv.field_size_limit(sys.maxsize)

cfg = rr.load_config(); groups, fields = rr.load_fields()
short = [f for f in fields if f["type"] != "long_text"]
lab2f = {f["label"]: f for f in fields}
samples = run.load_samples(cfg)
rows = {Path(r["document_path"]).stem: r for r in csv.DictReader(open(rr.BENCH / cfg["dataset"]["path"], newline="", encoding="utf-8"))}
pr = json.loads((RG / "progress.json").read_text())
run_dir = RG / pr["run"]
W = lambda s: " " + " ".join(re.findall(r"\w+", s.lower())) + " "

AGENT_RULES = {"identity": ["identity"], "addresses": ["addresses"], "people": ["people", "identity"],
               "finances": ["finances", "identity"], "texts": ["texts"],
               "examiner": ["examiner", "identity"], "trustees": ["trustees", "identity"], "others": ["others", "identity"]}

cls = {}   # (config, doc, field) -> class
for s in samples:
    L = clean(s["text"]).splitlines()
    need = defaultdict(set)
    for l in json.loads(rows[s["id"]]["labels"]):
        f = lab2f.get(l["label"])
        if f and f["type"] != "long_text" and W(l["text"]).strip():
            need[f["id"]].add(W(l["text"]))
    for g in rr.GRAPHS:
        for f in short:
            agent = rr.node_of(g, f)
            idx = set().union(*(rules.select(L, k) for k in AGENT_RULES[agent]))
            txt = W("\n".join(L[i] for i in sorted(idx)))
            vs = need.get(f["id"])
            if not vs:
                c = "unlabelled"
            else:
                hit = [v in txt for v in vs]
                c = "covered" if (all(hit) if f["type"] == "list" else any(hit)) else "missed"
            cls[(g, s["id"], f["id"])] = c

for stp in pr["models"]:
    m = stp["id"]
    st, processed, fails = run.state_of(m, run_dir, samples, cfg, groups)
    ans = defaultdict(dict)
    for config in run.CONFIGS:
        for (x, r), rec in run.read_answers(run_dir, m, config, processed).items():
            ans[(x, config)][r] = rec["answers"]
    vals = lambda x, c, f: [run.value(f, a[rr.node_of(c, f)][f["id"]]) for _, a in sorted(ans[(x, c)].items())]
    print(f"\n===== {m}")
    for g in rr.GRAPHS:
        print(f"--- single vs {g}")
        print(f"{'class':11s} {'pairs':>5s} | {'empty single':>12s} {'empty graph':>11s} | {'H single':>8s} {'H graph':>8s}")
        summed = {}
        for c in ("covered", "missed", "unlabelled"):
            pairs = [(s["id"], f) for s in samples for f in short if cls[(g, s["id"], f["id"])] == c]
            summed[c] = sum(run.entropy(vals(x, "single", f)) - run.entropy(vals(x, g, f)) for x, f in pairs)
            es = [v for x, f in pairs for v in vals(x, "single", f)]
            eg = [v for x, f in pairs for v in vals(x, g, f)]
            hs = run.mean([run.entropy(vals(x, "single", f)) for x, f in pairs])
            hg = run.mean([run.entropy(vals(x, g, f)) for x, f in pairs])
            print(f"{c:11s} {len(pairs):5d} | {100*sum(v=='' for v in es)/len(es):11.1f}% {100*sum(v=='' for v in eg)/len(eg):10.1f}% | {hs:8.3f} {hg:8.3f}")
        tot = sum(summed.values())
        print("share of the difference single minus graph, summed over all pairs: "
              + ", ".join(f"{c} {100 * v / tot:.1f}%" for c, v in summed.items()))
        # per-sample test on covered pairs only, as in the report
        xs, xg = [], []
        for s in samples:
            fs = [f for f in short if cls[(g, s["id"], f["id"])] == "covered"]
            if not fs:
                continue
            xs.append(run.mean([run.entropy(vals(s["id"], "single", f)) for f in fs]))
            xg.append(run.mean([run.entropy(vals(s["id"], g, f)) for f in fs]))
        d = [a - b for a, b in zip(xs, xg)]
        lo, hi = run.bootstrap(d)
        print(f"covered only, per sample: samples {len(d)}  single {run.mean(xs):.3f}  graph {run.mean(xg):.3f}  "
              f"diff {run.mean(d):.3f} [{lo:.3f}, {hi:.3f}]  more/less stable {sum(v>1e-12 for v in d)}/{sum(v<-1e-12 for v in d)}  "
              f"p signs {run.sign_test(d):.3g}")

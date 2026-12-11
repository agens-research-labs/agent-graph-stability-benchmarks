"""Model-free check on year swaps in the finances of benchmark-4 (10 December 2026, after the run, exploratory).

Question: can an agent give the same answer in all 10 repetitions, have both amounts of an item in its text, and still
put them in the wrong years? The check looks for one observed case in the saved answers of gemma4-31b-cloud, single
node and graph A (`rules`).

Pairs (report x item, items: cash in hand, net assets, net income) are kept when:
  - the current and the previous year each have one labelled amount (after `run.value`), and the two differ;
  - both amounts are in the text that the agent finances of graph A receives (rules finances and identity, after
    `clean.py`), with the same comparison as `empties.py` (words of the label in the words of the text).
A pair is flagged when, in all 10 answers of a configuration, the current-year field holds the amount labelled for
the previous year and the previous-year field the amount labelled for the current year.

A flag is only a case to read: the labels can be wrong too. For every flag the script prints the lines of the
report that hold the amounts and the headings of their columns; whether the swap is real is decided by reading them
(README, "Check on year swaps").
Run: python3 check_year_swaps.py > check_year_swaps_out.txt
"""
import importlib.util, json, re, sys, csv
from collections import defaultdict
from pathlib import Path

RG = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("run_rules", RG / "run_rules.py")
rr = importlib.util.module_from_spec(spec); sys.argv = ["x"]; spec.loader.exec_module(rr)
run = rr.run
sys.path.insert(0, str(RG / "utilities")); import rules
sys.path.insert(0, str(rr.BENCH / "utilities")); from clean import clean
csv.field_size_limit(sys.maxsize)

MODEL = "gemma4-31b-cloud"
CONFIGS = ["single", "rules"]
ITEMS = ["cash_in_hand", "net_assets", "net_income"]
HEADING = re.compile(r"\b(year|20\d\d|19\d\d)\b", re.I)
AMOUNTS = re.compile(r"\d[,.]\d")

cfg = rr.load_config(); groups, fields = rr.load_fields()
lab2f = {f["label"]: f for f in fields}
fid = {f["id"]: f for f in fields}
samples = run.load_samples(cfg)
rows = {Path(r["document_path"]).stem: r for r in csv.DictReader(open(rr.BENCH / cfg["dataset"]["path"], newline="", encoding="utf-8"))}
pr = json.loads((RG / "progress.json").read_text())
run_dir = RG / pr["run"]
W = lambda s: " " + " ".join(re.findall(r"\w+", s.lower())) + " "

pairs = []   # (doc, item, labelled current, labelled previous, label texts current, label texts previous)
lines = {}
for s in samples:
    L = clean(s["text"]).splitlines()
    lines[s["id"]] = L
    idx = set().union(*(rules.select(L, k) for k in ["finances", "identity"]))
    txt = W("\n".join(L[i] for i in sorted(idx)))
    lab = defaultdict(list)
    for l in json.loads(rows[s["id"]]["labels"]):
        f = lab2f.get(l["label"])
        if f:
            lab[f["id"]].append(l["text"])
    for it in ITEMS:
        c, p = it + "_current_year_end", it + "_previous_year_end"
        vc = {run.value(fid[c], t) for t in lab[c]}
        vp = {run.value(fid[p], t) for t in lab[p]}
        if len(vc) != 1 or len(vp) != 1 or vc == vp or "" in vc | vp:
            continue
        if any(W(t) in txt for t in lab[c]) and any(W(t) in txt for t in lab[p]):
            pairs.append((s["id"], it, vc.pop(), vp.pop(), sorted(set(lab[c])), sorted(set(lab[p]))))

print(f"model {MODEL}, run {pr['run']}")
print(f"pairs report x item with two distinct labelled amounts, both in the text of finances in graph A: {len(pairs)}")
for it in ITEMS:
    print(f"  {it}: {sum(x[1] == it for x in pairs)}")

st, processed, fails = run.state_of(MODEL, run_dir, samples, cfg, groups)
flags = []
for config in CONFIGS:
    ans = defaultdict(dict)
    for (x, r), rec in run.read_answers(run_dir, MODEL, config, processed).items():
        ans[x][r] = rec["answers"]
    n = 0
    for x, it, vc, vp, tc, tp in pairs:
        c, p = it + "_current_year_end", it + "_previous_year_end"
        A = [a for _, a in sorted(ans[x].items())]
        gc = [run.value(fid[c], a[rr.node_of(config, fid[c])][c]) for a in A]
        gp = [run.value(fid[p], a[rr.node_of(config, fid[p])][p]) for a in A]
        if len(A) == 10 and all(v == vp for v in gc) and all(v == vc for v in gp):
            n += 1
            flags.append((config, x, it, tc, tp, (sorted(set(gc)), sorted(set(gp)))))
    print(f"{config}: repetitions per report {sorted({len(v) for v in ans.values()})}, flags {n}")

print(f"\nflags in all: {len(flags)}")
for config, x, it, tc, tp, (gc, gp) in flags:
    print(f"\n===== {config}  {x}  {it}")
    print(f"labelled: current {tc}  previous {tp}")
    print(f"answered in all 10 repetitions: current {gc}  previous {gp}")
    L = lines[x]
    keys = {k for t in tc + tp for k in [t.strip(), t.strip().strip("()")]}
    hits = [i for i, l in enumerate(L) if any(k and k in l for k in keys)]
    show = set()
    for i in hits:
        show.add(i)
        # the closest lines above with words (the label of the row) and with a year (the heading of the columns)
        words = [j for j in range(max(0, i - 12), i) if re.search(r"[A-Za-z]{3}", L[j])]
        show.update(words[-2:])
        above = [j for j in range(max(0, i - 40), i) if HEADING.search(L[j]) and not AMOUNTS.search(L[j])]
        show.update(above[-1:])
    print("lines of the report (after clean.py) with the amounts, the two lines with words and the heading with a year")
    print("closest above each of them:")
    for j in sorted(show):
        print(f"  {j:5d} | {L[j]}")

"""Model-free counts for the hypothesis of 4 December 2026: the task of RealKIE is already contained (one report, fixed
fields, a closed set of possible answers), so the single node has little room to be unstable; and dividing the report
among agents gives them texts that overlap (not disjoint subsets).

Reads only saved files: benchmark-1-2/data/test.csv (text and labels), benchmark-4/utilities/rules.py (the lines
of every agent) and the answers of the run of the graph of the rules (benchmark-4/progress.json). Calls no model.

1. Single node: share of report x short field whose answer is identical in all 10 repetitions; share of the total
   entropy carried by the 10% of pairs with the highest entropy.
2. Overlap: report x field where the agent has the labelled value of its field in its text (covered, as
   benchmark-4/empties.py) AND its text holds a labelled value of the same kind that belongs to a field of another
   agent, on lines that do not hold the agent's own value (so they could be removed). Kinds (chosen before counting):
   dates (year_ended, examination_date), organizations (charity_name, bank_name, independent_examiner_company,
   named_donor), persons (trustee_name, independent_examiner_name, named_employee, named_donor). Only these kinds can
   cross two agents: addresses, amounts, registration numbers and events/projects are each read by one agent.
3. For the covered pairs of these fields, with and without a foreign value: mean entropy of the agent and number of
   pairs whose answer is not identical in the 10 repetitions (the most a test that removes the foreign value could
   improve).

Usage: python3 overlap_count.py > out.txt
"""
import csv
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RG = ROOT / "benchmark-4"
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("run_rules", RG / "run_rules.py")
rr = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0]]
spec.loader.exec_module(rr)
run = rr.run
sys.path.insert(0, str(RG / "utilities"))
import rules  # noqa: E402
sys.path.insert(0, str(rr.BENCH / "utilities"))
from clean import clean  # noqa: E402

csv.field_size_limit(sys.maxsize)
cfg = rr.load_config()
groups, fields = rr.load_fields()
samples = run.load_samples(cfg)
short = [f for f in fields if f["type"] != "long_text"]
by_id = {f["id"]: f for f in fields}
lab2f = {f["label"]: f for f in fields}
rows = list(csv.DictReader(open(rr.BENCH / cfg["dataset"]["path"], newline="", encoding="utf-8")))
pr = json.loads((RG / "progress.json").read_text(encoding="utf-8"))
run_dir = RG / pr["run"]
W = lambda s: " " + " ".join(re.findall(r"\w+", s.lower())) + " "
AGENT_RULES = {"identity": ["identity"], "addresses": ["addresses"], "people": ["people", "identity"],
               "finances": ["finances", "identity"], "texts": ["texts"],
               "examiner": ["examiner", "identity"], "trustees": ["trustees", "identity"], "others": ["others", "identity"]}
KINDS = {"date": ["year_ended", "examination_date"],
         "organization": ["charity_name", "bank_name", "independent_examiner_company", "named_donor"],
         "person": ["trustee_name", "independent_examiner_name", "named_employee", "named_donor"]}
kinds_of = defaultdict(set)
for k, ids in KINDS.items():
    for i in ids:
        kinds_of[i].add(k)


def answers(m, config):
    st, processed, _ = run.state_of(m, run_dir, samples, cfg, groups)
    a = defaultdict(dict)
    for (x, r), rec in run.read_answers(run_dir, m, config, processed).items():
        a[x][r] = rec["answers"]
    return a


def entropy(a, x, config, f):
    node = rr.node_of(config, f)
    return run.entropy([run.value(f, a[x][r][node][f["id"]]) for r in sorted(a[x])])


print("== 1. Single node (run of 4 December 2026), 26 short fields")
for stp in pr["models"]:
    m = stp["id"]
    a = answers(m, "single")
    H = sorted((entropy(a, x, "single", f) for x in a for f in short), reverse=True)
    print(f"{m:18s} report x field {len(H)}; identical in all 10 repetitions {100 * sum(h < 1e-12 for h in H) / len(H):.1f}%; "
          f"the 10% of pairs with the highest entropy carry {100 * sum(H[:len(H) // 10]) / sum(H):.0f}% of the total")

for g in rr.GRAPHS:
    cases, covered, examples = {}, Counter(), []
    for r in rows:
        x = Path(r["document_path"]).stem
        L = clean(r["text"]).splitlines()
        WL = [W(y) for y in L]
        vals = defaultdict(set)
        for l in json.loads(r["labels"]):
            f = lab2f.get(l["label"])
            if f and f["type"] != "long_text" and W(l["text"]).strip():
                vals[f["id"]].add(W(l["text"]))
        for f in short:
            if f["id"] not in vals or not kinds_of[f["id"]]:
                continue
            agent = rr.node_of(g, f)
            idx = sorted(set().union(*(rules.select(L, k) for k in AGENT_RULES[agent])))
            own = vals[f["id"]]
            hit = [v in W("\n".join(L[i] for i in idx)) for v in own]
            if not (all(hit) if f["type"] == "list" else any(hit)):
                continue
            covered[f["id"]] += 1
            found = False
            for o in short:
                if o["id"] == f["id"] or rr.node_of(g, o) == agent or not (kinds_of[o["id"]] & kinds_of[f["id"]]):
                    continue
                for v in sorted(vals.get(o["id"], ())):
                    if v in own:
                        continue
                    lines = [i for i in idx if v in WL[i] and not any(w in WL[i] for w in own)]
                    if lines:
                        found = True
                        if len(examples) < 4:
                            examples.append(f"{x[:8]} {f['id']} <- {o['id']}: {L[lines[0]][:70]!r}")
            cases[(x, f["id"])] = found
    print(f"\n== 2. Graph {g}: covered pairs with a value of the same kind of another agent's field, on removable lines")
    for fid in covered:
        print(f"  {fid:28s} {sum(v for (_, i), v in cases.items() if i == fid):4d} of {covered[fid]:4d} covered")
    print(f"  total {sum(cases.values())} of {len(cases)}")
    for e in examples:
        print(f"  example: {e}")
    print(f"== 3. Graph {g}: entropy of the agent on these pairs")
    for stp in pr["models"]:
        m = stp["id"]
        a = answers(m, g)
        for flag in (True, False):
            H = [entropy(a, x, g, by_id[fid]) for (x, fid), v in cases.items() if v == flag]
            print(f"  {m:18s} {'with a foreign value   ' if flag else 'without a foreign value'}: pairs {len(H):4d}, "
                  f"mean entropy {sum(H) / len(H):.3f}, not identical in the 10 repetitions {sum(h > 1e-12 for h in H)}")

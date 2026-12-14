#!/usr/bin/env python3
"""Response disagreement: identical answers, disagreement probability between two repetitions, and their association
with the correspondence with the annotations. Model-free; protocol in PROTOCOL.md.

    python3 response_disagreement.py         # controls, then out.txt and report.md

Every control of PROTOCOL.md runs first; the script stops at the first failure, before writing anything. Nothing outside
this folder is written: the md5 of every file of the folders read is checked before and after.
"""
import csv
import hashlib
import importlib.util
import io
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
csv.field_size_limit(sys.maxsize)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
AAD = ROOT / "annotation-agreement"
B12 = ROOT / "benchmark-1-2"
B3 = ROOT / "benchmark-3"
READ_FOLDERS = [B12, B3, ROOT / "benchmark-4", ROOT / "benchmark-4-val", ROOT / "rules-unseen", ROOT / "context-test",
                ROOT / "range-measure", AAD, ROOT / "overlap-count"]
AA_REPORT_MD5 = "ecba93a5e1883a09e4cecefbc2b259d1"
PUBLISHED = {"gemma4-31b-cloud": "92.1", "haiku-5.5-cloud": "85.9"}     # overlap-count/out.txt
NAME = {"rules": "A", "rules_people3": "B"}
TOL = 1e-12


def fail(text):
    sys.exit("CONTROL FAILED, nothing written: " + text)


def snapshot():
    out = {}
    for folder in READ_FOLDERS:
        for p in sorted(folder.rglob("*")):
            # the locks the scripts make at every start and the caches of Python are not results (bench.py: LOCKS)
            if p.is_file() and p.name not in (".run.lock", ".lock") and "__pycache__" not in p.parts:
                out[str(p)] = hashlib.md5(p.read_bytes()).hexdigest()
    return out


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    argv, sys.argv = sys.argv, ["x"]
    try:
        spec.loader.exec_module(module)
    finally:
        sys.argv = argv
    return module


BEFORE = snapshot()
if hashlib.md5((AAD / "report.md").read_bytes()).hexdigest() != AA_REPORT_MD5:
    fail("annotation-agreement/report.md has not the md5 of the protocol")
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(AAD))
import measures as MS  # noqa: E402

AA = load("annotation_agreement", AAD / "annotation_agreement.py")     # benchmark 4: answers, classes, criterion
OUT = io.StringIO()


def say(*a):
    print(*a, file=OUT)


def f3(x):
    return "n/a" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.3f}"


def nanmean(xs):
    xs = [x for x in xs if x is not None and not (isinstance(x, float) and math.isnan(x))]
    return sum(xs) / len(xs) if xs else float("nan")


def cname(c):
    return NAME.get(c, c)


# ---------------------------------------------------------------- the benchmarks (questions 1 and 2)

def read_metrics(path):
    with open(path, newline="", encoding="utf-8") as f:
        return {(r["model"], r["measure"], r["config_a"], r["config_b"]): r for r in csv.DictReader(f)}


def answers_of(run, run_dir, m, samples, cfg, groups, configs):
    st, processed, _ = run.state_of(m, run_dir, samples, cfg, groups)
    ans = defaultdict(dict)
    for c in configs:
        for (x, r), rec in run.read_answers(run_dir, m, c, processed).items():
            ans[(x, c)][r] = rec["answers"]
    return ans


def comp(title, fields, a, b, main=False, ref=None):
    return {"title": title, "fields": fields, "a": a, "b": b, "main": main, "ref": ref}


def against(short, groups, a, b, ref_of, main=True):
    out = [comp("26 short fields", short, a, b, main, ref_of("Mean entropy of the 26 short fields"))]
    for gr in groups:
        fs = [f for f in short if f["group"] == gr]
        out.append(comp(f"group {gr} ({len(fs)})", fs, a, b, False,
                        ref_of(f"Group {gr}: mean entropy of its {len(fs)} fields")))
    return out


def benchmark_1_2():
    run = load("run_b12", B12 / "run.py")
    cfg = run.load_config()
    groups, fields = run.load_fields()
    short = [f for f in fields if f["type"] != "long_text"]
    samples = run.load_samples(cfg)
    pr = json.loads(run.PROGRESS.read_text(encoding="utf-8"))
    run_dir = B12 / pr["run"]
    node = lambda c, f: "single" if c == "single" else f["group"]
    out = []
    for bench, base, fixed, agents in (("benchmark_1", "graph", "graph_fixed", list(run.GROUPS_WITH_IDENTITY)),
                                       ("benchmark_2", "split", "split_fixed", list(groups))):
        met = read_metrics(run_dir / bench / "resume" / "metrics.csv")
        models = {}
        for stp in pr["models"]:
            m = stp["id"]
            ans = answers_of(run, run_dir, m, samples, cfg, groups, ("single", base, fixed))
            ref = lambda label, a, b, m=m: ("metrics", met.get((m, label, a, b)))
            comps = against(short, groups, "single", base, lambda lab: ref(lab, "single", base))
            for gr in agents:
                fs = [f for f in short if f["group"] == gr]
                comps.append(comp(f"agent {gr} ({len(fs)})", fs, base, fixed, False, ref(gr, base, fixed)))
            models[m] = {"ans": ans, "comps": comps}
        out.append({"name": "Benchmark " + bench[-1], "run": run, "ids": [s["id"] for s in samples],
                    "R": cfg["repetitions"], "node": node, "models": models})
    return out


def benchmark_3():
    v4 = load("run_v4", B3 / "run_v4.py")
    run = v4.run
    cfg = v4.load_config()
    groups, fields = v4.load_fields()
    short = [f for f in fields if f["type"] != "long_text"]
    samples = run.load_samples(cfg)
    pr = json.loads(run.PROGRESS.read_text(encoding="utf-8"))
    run_dir = v4.HERE / pr["run"]
    met = read_metrics(run_dir / "report" / "metrics.csv")
    svf = (B3 / "single_vs_fixed.txt").read_text(encoding="utf-8")
    node = lambda c, f: "single" if c == "single" else f["group"]
    models = {}
    for stp in pr["models"]:
        m = stp["id"]
        ans = answers_of(run, run_dir, m, samples, cfg, groups, run.CONFIGS)
        ref = lambda label, a, b, m=m: ("metrics", met.get((m, label, a, b)))
        comps = against(short, groups, "single", "split", lambda lab: ref(lab, "single", "split"))
        for gr in groups:
            fs = [f for f in short if f["group"] == gr]
            comps.append(comp(f"agent {gr} ({len(fs)})", fs, "split", "split_fixed", False, ref(gr, "split", "split_fixed")))
        svf_rows = against(short, groups, "single", "split_fixed", lambda lab: None)
        svf_rows[0]["ref"] = ("svf", (svf, m))
        comps += svf_rows
        models[m] = {"ans": ans, "comps": comps}
    return {"name": "Benchmark 3", "run": run, "ids": [s["id"] for s in samples], "R": cfg["repetitions"],
            "node": node, "models": models}


def benchmark_4():
    E, rr, run = AA.E, AA.rr, AA.run
    met = read_metrics(E["run_dir"] / "report" / "metrics.csv")
    short, groups = AA.SHORT, E["groups"]
    people = [f for f in short if f["group"] == "people"]
    others = [f for f in short if f["group"] != "people"]
    models = {}
    for m in AA.MODELS:
        ans = AA.test_answers(m)
        ref = lambda label, a, b, m=m: ("metrics", met.get((m, label, a, b)))
        comps = []
        for g in rr.GRAPHS:
            comps += against(short, groups, "single", g, lambda lab, g=g: ref(lab, "single", g))
        A, B = rr.GRAPHS
        comps.append(comp("people (7), A vs B", people, A, B, False, ref("People: mean entropy of its 7 fields", A, B)))
        for a_, ids in rr.PEOPLE3.items():
            fs = [AA.BY_ID[i] for i in ids]
            comps.append(comp(f"fields of the agent {a_} of B ({len(fs)})", fs, A, B, False,
                              ref(f"Fields of the agent {a_} of B ({len(fs)})", A, B)))
        comps.append(comp(f"control, the {len(others)} other short fields", others, A, B, False,
                          ref(f"Control: the {len(others)} short fields of the other groups (same agents in A and B)", A, B)))
        models[m] = {"ans": ans, "comps": comps}
    return {"name": "Benchmark 4, test", "run": run, "ids": [s["id"] for s in E["samples"]],
            "R": E["cfg"]["repetitions"], "node": lambda c, f: rr.node_of(c, f), "models": models}


def benchmark_4_val():
    vr = AA.vr
    ids = list(vr.val_rows())
    models = {}
    for m in AA.MODELS:
        ans = AA.val_answers(m)
        rep = (vr.HERE / "results" / m / "report.md").read_text(encoding="utf-8")
        comps = against(vr.SHORT, vr.GROUPS, "single", "rules", lambda lab: ("val", (rep, lab)))
        models[m] = {"ans": ans, "comps": comps}
    return {"name": "Benchmark 4, validation replica", "run": vr.run, "ids": ids, "R": vr.R,
            "node": lambda c, f: vr.rr.node_of(c, f), "models": models}


def check_ref(bench, m, c, n, ha, hb, hd):
    """The mean entropies and the difference computed here against the original report."""
    got = (f3(ha), f3(hb), f3(hd))
    kind, ref = c["ref"] if c["ref"] else (None, None)
    where = f"{bench['name']}, {m}, {c['title']} ({c['a']} vs {c['b']})"
    if kind is None:
        return "no saved row"
    if kind == "metrics":
        if ref is None:
            fail(f"{where}: no row in metrics.csv")
        if int(ref["samples"]) != n:
            fail(f"{where}: {n} reports, the report has {ref['samples']}")
        if got != (ref["mean_a"], ref["mean_b"], ref["difference"]):
            fail(f"{where}: entropies {got}, the report has {(ref['mean_a'], ref['mean_b'], ref['difference'])}")
        return "metrics.csv"
    if kind == "val":
        text, label = ref
        row = f"| {label} | {n} | {got[0]} | {got[1]} | {got[2]} |"
        if not any(l_.startswith(row) for l_ in text.splitlines()):
            fail(f"{where}: row {row} not in the validation report")
        return "report.md"
    text, model = ref
    row = f"| {model} | {n} | {got[0]} | {got[1]} | {got[2]} |"
    if not any(l_.startswith(row) for l_ in text.splitlines()):
        fail(f"{where}: row {row} not in single_vs_fixed.txt")
    return "single_vs_fixed.txt"


def measure_comparison(bench, m, c):
    run, R, node = bench["run"], bench["R"], bench["node"]
    ans = bench["models"][m]["ans"]
    a, b = c["a"], c["b"]
    used = [s for s in bench["ids"] if all(len(ans.get((s, x), {})) == R for x in (a, b))]
    res = {"used": len(used), "pairs": len(used) * len(c["fields"]), "per": {}, "pool": {}, "fields": {}}
    H = {}
    for x in (a, b):
        inv_r, d_r, h_r = [], [], []
        pool = {"pairs": 0, "answers": 0, "inv": 0, "inv_empty": 0, "d_sum": 0.0, "classes": Counter()}
        per_field = defaultdict(lambda: [0, 0, 0.0])          # pairs, invariant, sum of D
        for s in used:
            invs, ds, hs = [], [], []
            for f in c["fields"]:
                vals = [run.value(f, rec[node(x, f)][f["id"]]) for _, rec in sorted(ans[(s, x)].items())]
                if len(vals) != R:
                    fail(f"{bench['name']} {m} {s} {x} {f['id']}: {len(vals)} answers, not {R}")
                inv = MS.invariant(vals)
                d, d2, h = MS.disagreement(vals), MS.disagreement_formula(vals), run.entropy(vals)
                if abs(d - d2) > TOL:
                    fail(f"{bench['name']} {m} {s} {x} {f['id']}: D {d} by counting, {d2} by the formula")
                if inv != (abs(h) < TOL) or inv != (d == 0):
                    fail(f"{bench['name']} {m} {s} {x} {f['id']}: invariant {inv}, entropy {h}, D {d}")
                invs.append(float(inv))
                ds.append(d)
                hs.append(h)
                pool["pairs"] += 1
                pool["answers"] += len(vals)
                pool["inv"] += inv
                pool["inv_empty"] += inv and vals[0] == ""
                pool["d_sum"] += d
                pool["classes"][MS.d_class(d)] += 1
                pf = per_field[f["id"]]
                pf[0] += 1
                pf[1] += inv
                pf[2] += d
            inv_r.append(run.mean(invs))
            d_r.append(run.mean(ds))
            h_r.append(run.mean(hs))
        if pool["pairs"] != res["pairs"] or pool["answers"] != res["pairs"] * R:
            fail(f"{bench['name']} {m} {x}: denominators {pool['pairs']} pairs, {pool['answers']} answers")
        res["per"][x] = (inv_r, d_r)
        res["pool"][x] = pool
        res["fields"][x] = per_field
        H[x] = h_r
    hd = [p - q for p, q in zip(H[a], H[b])]
    res["ref"] = check_ref(bench, m, c, len(used), run.mean(H[a]), run.mean(H[b]), run.mean(hd))
    for k, idx in (("inv", 0), ("d", 1)):
        xa, xb = res["per"][a][idx], res["per"][b][idx]
        d = [p - q for p, q in zip(xa, xb)]
        lo, hi = run.bootstrap(d)
        res[k] = (run.mean(xa), run.mean(xb), run.mean(d), lo, hi)
    return res


def published_check(bench):
    """Benchmark 4, test, single: pooled share of invariant pairs over all the reports complete in single."""
    run, R, node = bench["run"], bench["R"], bench["node"]
    ov = (ROOT / "overlap-count" / "out.txt").read_text(encoding="utf-8")
    lines = []
    for m, mod in bench["models"].items():
        ans = mod["ans"]
        used = [s for s in bench["ids"] if len(ans.get((s, "single"), {})) == R]
        n = inv = 0
        for s in used:
            for f in AA.SHORT:
                vals = [run.value(f, rec[node("single", f)][f["id"]]) for _, rec in sorted(ans[(s, "single")].items())]
                n += 1
                inv += MS.invariant(vals)
        got = f"{100 * inv / n:.1f}"
        if n != 2808 or got != PUBLISHED[m]:
            fail(f"{m}: {inv}/{n} invariant pairs = {got}%, published {PUBLISHED[m]}% of 2808")
        if f"{m:18s} report x field 2808; identical in all 10 repetitions {got}%" not in ov:
            fail(f"{m}: {got}% not in overlap-count/out.txt")
        lines.append(f"{m} {inv}/{n} = {got}%")
    return lines


# ---------------------------------------------------------------- question 3

SELECT = {"Recall, strict", "Recall, lenient", "Empty answers", "Lists complete, strict", "Lists complete, lenient",
          "Lists exact, strict", "Lists exact, lenient"}


def aa_sections():
    """annotation-agreement/report.md: (h2, h3, h4) -> its lines."""
    sec, h = defaultdict(set), ["", "", ""]
    for line in (AAD / "report.md").read_text(encoding="utf-8").splitlines():
        for lvl, mark in enumerate(("## ", "### ", "#### ")):
            if line.startswith(mark):
                h[lvl:] = [line] + [""] * (2 - lvl)
                break
        else:
            sec[tuple(h)].add(line)
    return sec


def share_table(pairs, a, b, ind, run):
    """ind(s, fid, c) -> (numerator, denominator) or None. Per report: sum num / sum den over the pairs of the report;
    reports where either configuration is undefined left out. Pooled: over all the pairs."""
    by = defaultdict(list)
    for s, fid in pairs:
        by[s].append(fid)
    xs = {}
    for c in (a, b):
        xs[c] = {}
        for s, fids in by.items():
            v = [ind(s, fid, c) for fid in fids]
            v = [t for t in v if t is not None]
            den = sum(t[1] for t in v)
            xs[c][s] = sum(t[0] for t in v) / den if den else float("nan")
    both = [s for s in by if not (math.isnan(xs[a][s]) or math.isnan(xs[b][s]))]
    d = [xs[a][s] - xs[b][s] for s in both]
    lo, hi = run.bootstrap(d)
    pool = {}
    for c in (a, b):
        v = [ind(s, fid, c) for s, fid in pairs]
        v = [t for t in v if t is not None]
        pool[c] = (sum(t[0] for t in v), sum(t[1] for t in v))
    return (len(both), nanmean([xs[a][s] for s in both]), nanmean([xs[b][s] for s in both]), nanmean(d), lo, hi,
            pool[a], pool[b])


def share_lines(title, rows, a, b, lines, unit="pairs"):
    A, B = cname(a), cname(b)
    lines += [f"#### {title}\n", f"| Category | Reports | {A} | {B} | Difference {A} − {B} [95% CI] | Pooled {A} | "
              f"Pooled {B} |", "|---|---|---|---|---|---|---|"]
    for label, (n, xa, xb, d, lo, hi, pa, pb) in rows:
        pa_s = f"{f3(pa[0] / pa[1]) if pa[1] else 'n/a'} ({pa[0]}/{pa[1]})"
        pb_s = f"{f3(pb[0] / pb[1]) if pb[1] else 'n/a'} ({pb[0]}/{pb[1]})"
        lines.append(f"| {label} | {n} | {f3(xa)} | {f3(xb)} | {f3(d)} [{f3(lo)}, {f3(hi)}] | {pa_s} | {pb_s} |")
    lines.append("")


def question_3(lines):
    run, rr, vr, E = AA.run, AA.rr, AA.vr, AA.E
    sec = aa_sections()
    eq = AA.equivalences()
    parts = {"test": E["rows"], "val": vr.val_rows()}
    anns = {p: AA.annotations(p, rows, eq)[0] for p, rows in parts.items()}
    test_ids = [s["id"] for s in E["samples"]]
    val_ids = list(parts["val"])
    cls = {("test", g): {(s, f["id"]): E["cls"][(g, s, f["id"])] for s in test_ids for f in AA.SHORT} for g in rr.GRAPHS}
    cls[("val", "rules")] = vr.classes(parts["val"], val_ids)
    for k, exp in AA.CLASS_COUNTS.items():
        got = Counter(cls[k].values())
        if (got["covered"], got["missed"], got["unlabelled"]) != exp or sum(got.values()) != 2808:
            fail(f"classes {k}: {dict(got)}, the protocol says {exp}")
    say(f"- classes covered / missed / unlabelled: " + "; ".join(
        f"{p} {cname(g)} {e[0]} / {e[1]} / {e[2]}" for (p, g), e in AA.CLASS_COUNTS.items()) + ", 2,808 pairs each")
    report_norm = {(p, s): run.norm_text(AA.clean(row["text"])).replace(" ", "")
                   for p, rows in parts.items() for s, row in rows.items()}
    LAB_SEL = [r for r in AA.LABELLED_ROWS if r[1] in SELECT]
    UNL_SEL = [r for r in AA.UNLABELLED_ROWS if r[1] in SELECT]
    n_checked = 0
    out_q3 = []

    for m in AA.MODELS:
        for p in ("test", "val"):
            ids = test_ids if p == "test" else val_ids
            ans = AA.test_answers(m) if p == "test" else AA.val_answers(m)
            configs = ("single",) + (rr.GRAPHS if p == "test" else ("rules",))
            used = AA.complete_in(ans, ids, *configs)
            for c in configs:
                n = sum(len(AA.raws(ans, s, c, f)) for s in AA.complete_in(ans, ids, c) for f in AA.SHORT)
                if n != 28080:
                    fail(f"{m} {p} {c}: {n} answers, not 28,080")
            if len(used) != 108:
                fail(f"{m} {p}: {len(used)} complete reports, not 108")

            # measures of every answer (annotation_agreement.measure) and categories
            M, V, CAT, PAIR = {}, {}, {}, {}
            mixed = []
            for s in used:
                for f in AA.SHORT:
                    ann = anns[p].get((s, f["id"]))
                    for c in configs:
                        raws = AA.raws(ans, s, c, f)
                        mv = [AA.measure(f, raw, ann, report_norm[(p, s)])[0] for raw in raws]
                        vals = [run.value(f, raw) for raw in raws]
                        M[(s, c, f["id"])], V[(s, c, f["id"])] = mv, vals
                        if ann is None:
                            PAIR[(s, c, f["id"], "u")] = MS.unlabelled_pair(vals)
                            continue
                        for tag in ("s", "l"):
                            try:
                                cats = [MS.answer_category(f["type"] == "list", x["empty"] == 1.0, x[f"matched_{tag}"],
                                                           x["n_ann"], x["n_ret"]) for x in mv]
                            except ValueError as e:
                                fail(f"{m} {p} {s} {c} {f['id']}: {e}")
                            CAT[(s, c, f["id"], tag)] = cats
                            PAIR[(s, c, f["id"], tag)] = MS.labelled_pair(vals, cats)
                            if PAIR[(s, c, f["id"], tag)][0] == MS.INV_MIXED:
                                mixed.append((s, c, f["id"], tag, vals[0], cats))

            # coherence with annotation-agreement
            h2 = f"## {m}, {'test (benchmark 4)' if p == 'test' else 'validation replica'}"
            comps = [("single", g) for g in configs[1:]] + ([tuple(rr.GRAPHS)] if p == "test" else [])
            allp = [(s, f["id"]) for s in used for f in AA.SHORT]
            lab = [k for k in allp if k in anns[p]]
            unl = [k for k in allp if k not in anns[p]]
            groups_of = {}
            for a, b in comps:
                if a == "single":
                    cl = cls[(p, b)]
                    klass = lambda s, fid, cl=cl: cl[(s, fid)]
                else:
                    ca, cb = cls[(p, a)], cls[(p, b)]
                    klass = lambda s, fid, ca=ca, cb=cb: ca[(s, fid)] if ca[(s, fid)] == cb[(s, fid)] else "changed"
                same = ", same class in A and B" if a != "single" else ""
                groups_of[(a, b)] = [
                    ("Labelled pairs, all" + (" (classes of A and B together)" if a != "single" else ""), lab, True),
                    ("Covered pairs" + same, [k for k in lab if klass(*k) == "covered"], True),
                    ("Missed pairs" + same, [k for k in lab if klass(*k) == "missed"], True),
                    ("Unlabelled pairs", unl, False)]
                h3 = f"### {AA.GRAPH_NAME[a]} against {AA.GRAPH_NAME[b]}"
                for title, pairs, labelled in groups_of[(a, b)]:
                    tmp = []
                    AA.table_lines(f"{title} ({len(pairs)})", AA.table(M, pairs, a, b, LAB_SEL if labelled else UNL_SEL),
                                   a, b, tmp)
                    key = (h2, h3, tmp[0].strip())
                    if key not in sec:
                        fail(f"{key}: section not in annotation-agreement/report.md")
                    for row in tmp[3:]:
                        if row and row not in sec[key]:
                            fail(f"{key}: row not in annotation-agreement/report.md: {row}")
                        n_checked += bool(row)
                    # categories add up, and agree with lists complete and exact
                    for c in (a, b):
                        if not labelled:
                            continue
                        for tag in ("s", "l"):
                            cnt = Counter(x for s, fid in pairs for x in CAT[(s, c, fid, tag)])
                            if sum(cnt.values()) != len(pairs) * AA.R:
                                fail(f"{key} {c} {tag}: categories add up to {sum(cnt.values())}")
                            lp = [(s, fid) for s, fid in pairs if AA.BY_ID[fid]["type"] == "list"]
                            if not lp:
                                continue
                            lc = [x for s, fid in lp for x in CAT[(s, c, fid, tag)]]
                            comp_ = sum(x in MS.FULL_LIKE for x in lc) / len(lc)
                            exact = sum(x == MS.FULL for x in lc) / len(lc)
                            if abs(comp_ - AA.pooled(M, lp, c, f"complete_{tag}", None)) > TOL or \
                                    abs(exact - AA.pooled(M, lp, c, f"exact_{tag}", None)) > TOL:
                                fail(f"{key} {c} {tag}: full / full with additional items differ from lists "
                                     "complete / exact")

            # tables
            lines.append(f"## {m}, {'test (benchmark 4)' if p == 'test' else 'validation replica'}\n")
            for a, b in comps:
                lines.append(f"### {AA.GRAPH_NAME[a]} against {AA.GRAPH_NAME[b]}\n")
                dmg = [k for k in lab if not AA.damaged(AA.BY_ID[k[1]], anns[p][k])]
                groups = groups_of[(a, b)][:3] + [
                    ("Labelled pairs without labels damaged by OCR (dates, amounts)", dmg, True)]
                for title, pairs, _ in groups:
                    for tag, crit in (("s", "strict"), ("l", "lenient")):
                        rows = []
                        firsts = [*(f"invariant, {x}" for x in MS.ANSWER_CATEGORIES), MS.INV_MIXED,
                                  MS.VAR_BEST_FULL, MS.VAR_BEST_PARTIAL, MS.VAR_BEST_NONE]
                        for cat in firsts:
                            def ind(s, fid, c, cat=cat, tag=tag):
                                first = PAIR[(s, c, fid, tag)][0]
                                inv = PAIR[(s, c, fid, tag)][1] is None
                                name = f"invariant, {first}" if inv and first != MS.INV_MIXED else first
                                return (int(name == cat), 1)
                            rows.append((cat.capitalize(), share_table(pairs, a, b, ind, run)))
                        for cat in (MS.VAR_ALL_FULL, MS.VAR_SOME_FULL, MS.VAR_NO_FULL):
                            rows.append((cat.capitalize(), share_table(
                                pairs, a, b, lambda s, fid, c, cat=cat, tag=tag: (int(PAIR[(s, c, fid, tag)][1] == cat), 1),
                                run)))
                        rows.append(("Variable, full and empty answers both present", share_table(
                            pairs, a, b, lambda s, fid, c, tag=tag: (int(PAIR[(s, c, fid, tag)][3]), 1), run)))
                        rows.append(("Full answers / answers of variable pairs", share_table(
                            pairs, a, b, lambda s, fid, c, tag=tag: None if PAIR[(s, c, fid, tag)][1] is None
                            else (PAIR[(s, c, fid, tag)][2], AA.R), run)))
                        share_lines(f"{title} ({len(pairs)}), {crit} criterion", rows, a, b, lines)
                        if title.startswith("Labelled pairs, all") or title.startswith("Covered") or \
                                title.startswith("Missed"):
                            # variable pairs by number of full answers, 0 to R
                            hist = {c: Counter(PAIR[(s, c, fid, tag)][2] for s, fid in pairs
                                               if PAIR[(s, c, fid, tag)][1] is not None) for c in (a, b)}
                            target = lines if tag == "s" else out_q3
                            if tag == "l":
                                out_q3.append(f"\n{m} {p} {cname(a)} vs {cname(b)}, {title} ({len(pairs)}), lenient")
                            target += [f"Variable pairs by number of full answers out of {AA.R} ({crit}):\n",
                                       f"| Full answers | " + " | ".join(str(i) for i in range(AA.R + 1)) + " | Total |",
                                       "|---|" + "---|" * (AA.R + 2)]
                            for c in (a, b):
                                target.append(f"| {cname(c)} | " + " | ".join(str(hist[c][i]) for i in range(AA.R + 1))
                                              + f" | {sum(hist[c].values())} |")
                            target.append("")
                title, pairs, _ = groups_of[(a, b)][3]
                rows = [(cat.capitalize(), share_table(
                    pairs, a, b, lambda s, fid, c, cat=cat: (int(PAIR[(s, c, fid, "u")] == cat), 1), run))
                    for cat in MS.UNLABELLED_CATEGORIES]
                share_lines(f"{title} ({len(pairs)}), no judgment of correctness", rows, a, b, lines)

            # cross tables of the answers, per configuration, labelled pairs
            for c in configs:
                for tag, crit in (("s", "strict"), ("l", "lenient")):
                    ct = {k: Counter() for k in ("invariant", "variable")}
                    for s, fid in lab:
                        kind = "invariant" if PAIR[(s, c, fid, tag)][1] is None else "variable"
                        ct[kind].update(CAT[(s, c, fid, tag)])
                    out_q3.append(f"\n{m} {p} {cname(c)}, labelled pairs ({len(lab)}), answers by category, {crit}: "
                                  + "; ".join(f"{k}: " + ", ".join(f"{x} {ct[k][x]}" for x in MS.ANSWER_CATEGORIES)
                                              for k in ct))
            out_q3.append(f"\n{m} {p}: invariant pairs whose answers fall in different categories: {len(mixed)}")
            for s, c, fid, tag, v, cats in mixed:
                out_q3.append(f"  {s[:8]} {cname(c)} {fid} {'strict' if tag == 's' else 'lenient'}: {v!r} {cats}")
            say(f"- {m} {p}: 28,080 answers per configuration, 108 complete reports; categories add up; lists "
                f"complete and exact equal to annotation-agreement")
    say(f"- rows of annotation-agreement/report.md rebuilt from the measures of this script and found in the same "
        f"section: {n_checked}")
    return out_q3


# ---------------------------------------------------------------- main

def main():
    benches = benchmark_1_2() + [benchmark_3(), benchmark_4(), benchmark_4_val()]
    say("Controls (PROTOCOL.md); the script stops at the first failure")
    lines = ["# Response disagreement\n",
             "Protocol in PROTOCOL.md. Model-free; nothing of the benchmarks is changed. Exploratory: no test, no "
             "correction. A pair is a report and a field. Invariant: the same answer, after the normalization of the "
             "benchmarks (`run.value`), in all the repetitions; two empty answers are equal. D: pairs of repetitions "
             "with different answers / R(R−1)/2 (45 with R = 10). Per report: mean over the pairs of the field set in "
             "the report, then over the reports; difference per report, first configuration minus the second, 95% "
             "interval by paired bootstrap over the reports (`run.bootstrap`). Pooled: over all the pairs together. "
             "The classes of D are descriptive, not thresholds of containment.\n",
             "All the controls of the protocol passed (out.txt).\n",
             "# Questions 1 and 2: invariant pairs and disagreement probability\n"]
    say(f"- published figure, benchmark 4, test, single, pooled share of invariant pairs: "
        + "; ".join(published_check(benches[3])) + " (as in overlap-count/out.txt)")
    fields_out = []
    for bench in benches:
        for m, mod in bench["models"].items():
            results = [(c, measure_comparison(bench, m, c)) for c in mod["comps"]]
            refs = Counter(r["ref"] for _, r in results)
            say(f"- {bench['name']}, {m}: {len(results)} comparisons; reports and mean entropies equal to the "
                f"original rows ({', '.join(f'{k} {v}' for k, v in refs.items())}); every pair with {bench['R']} "
                "answers; invariant = entropy 0 = D 0 and D by counting = D by the formula on every pair")
            lines.append(f"## {bench['name']}, {m}\n")
            hdr = lambda what: ["| Comparison | Configurations | Reports | Pairs | First | Second | Difference [95% CI] | "
                                f"Pooled first | Pooled second |", "|---|---|---|---|---|---|---|---|---|"]
            for key, what in (("inv", "Share of invariant pairs"), ("d", "Disagreement probability D")):
                lines += [f"### {what}\n"] + hdr(what)
                for c, r in results:
                    a, b = c["a"], c["b"]
                    pa, pb = r["pool"][a], r["pool"][b]
                    xa, xb, d, lo, hi = r[key]
                    if key == "inv":
                        qa, qb = f"{f3(pa['inv'] / pa['pairs'])} ({pa['inv']})", f"{f3(pb['inv'] / pb['pairs'])} ({pb['inv']})"
                    else:
                        qa, qb = f3(pa["d_sum"] / pa["pairs"]), f3(pb["d_sum"] / pb["pairs"])
                    name = f"**{c['title']}**" if c["main"] else c["title"]
                    lines.append(f"| {name} | {cname(a)} vs {cname(b)} | {r['used']} | {r['pairs']} | {f3(xa)} | "
                                 f"{f3(xb)} | {f3(d)} [{f3(lo)}, {f3(hi)}] | {qa} | {qb} |")
                lines.append("")
            lines += ["### Invariant pairs whose answer is empty\n",
                      "Two denominators: all the pairs of the set, and the invariant pairs of the set. Pooled.\n",
                      "| Comparison | Configurations | First: / all pairs | First: / invariant pairs | "
                      "Second: / all pairs | Second: / invariant pairs |", "|---|---|---|---|---|---|"]
            for c, r in results:
                cells = []
                for x in (c["a"], c["b"]):
                    q = r["pool"][x]
                    cells += [f"{f3(q['inv_empty'] / q['pairs'])} ({q['inv_empty']}/{q['pairs']})",
                              f"{f3(q['inv_empty'] / q['inv']) if q['inv'] else 'n/a'} ({q['inv_empty']}/{q['inv']})"]
                lines.append(f"| {c['title']} | {cname(c['a'])} vs {cname(c['b'])} | " + " | ".join(cells) + " |")
            lines += ["", "### Pairs by class of D, main rows (descriptive classes)\n",
                      "| Comparison | Configuration | Pairs | " + " | ".join(f"D {k}" for k in MS.D_CLASSES) + " |",
                      "|---|---|---|" + "---|" * len(MS.D_CLASSES)]
            for c, r in results:
                if not c["main"]:
                    continue
                for x in (c["a"], c["b"]):
                    q = r["pool"][x]
                    lines.append(f"| {c['title']} ({cname(c['a'])} vs {cname(c['b'])}) | {cname(x)} | {q['pairs']} | "
                                 + " | ".join(str(q["classes"][k]) for k in MS.D_CLASSES) + " |")
            lines.append("")
            for c, r in results:
                if not c["main"]:
                    continue
                fields_out.append(f"\n{bench['name']}, {m}, {cname(c['a'])} vs {cname(c['b'])}: per field, pooled "
                                  "(invariant pairs / pairs, mean D)")
                for f in c["fields"]:
                    cells = []
                    for x in (c["a"], c["b"]):
                        n, inv, ds = r["fields"][x][f["id"]]
                        cells.append(f"{cname(x)} {inv}/{n} {f3(ds / n)}")
                    fields_out.append(f"  {f['id']:30s} " + "; ".join(cells))

    lines += ["# Question 3: stability and correspondence with the annotations (benchmark 4)\n",
              "Classes and criteria of annotation-agreement/ (strict main, lenient sensitivity). Shares over the "
              "pairs of the class, except the last row of each table, whose denominator is the answers of the "
              "variable pairs. Invariant pairs take the category of their answer; variable pairs are classified by "
              "their best repetition and, apart, by their number of full answers (full: every annotated item matched, "
              "with or without additional items). Additional items are not errors: the annotations do not mark every "
              "value. Unlabelled pairs: no judgment of correctness. Pooled: share (count/denominator).\n"]
    out_q3 = question_3(lines)

    say("\nQuestions 1 and 2, per field" + "".join("\n" + x if not x.startswith("\n") else x for x in fields_out))
    say("\nQuestion 3: lenient histograms, answers by category, invariant pairs with a category not constant"
        + "".join("\n" + x if not x.startswith("\n") else x for x in out_q3))
    if snapshot() != BEFORE:
        fail("a file of the folders read changed during the run")
    say("\n- md5 of every file of the folders read: the same before and after")
    (HERE / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (HERE / "out.txt").write_text(OUT.getvalue(), encoding="utf-8")
    print(f"written {HERE / 'report.md'} and {HERE / 'out.txt'}")


if __name__ == "__main__":
    main()

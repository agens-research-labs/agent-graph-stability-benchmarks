#!/usr/bin/env python3
"""Correspondence of the stored answers of benchmark 4 (test) and of its validation replica with the RealKIE
annotations, kept apart from stability and containment. Model-free; protocol in PROTOCOL.md.

    python3 annotation_agreement.py          # controls, then out.txt and report.md

Every control of PROTOCOL.md runs first; the script stops at the first failure, before measuring. Nothing outside this
folder is written: the md5 of every file of the folders read is checked before and after.
"""
import csv
import hashlib
import importlib.util
import io
import json
import math
import random
import re
import sys
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from decimal import Decimal
from pathlib import Path

sys.dont_write_bytecode = True
csv.field_size_limit(sys.maxsize)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RG = ROOT / "benchmark-4"
RGV = ROOT / "benchmark-4-val"
RUN4 = RG / "results" / "run_2026-12-04_14-18-03"
READ_FOLDERS = [ROOT / "benchmark-1-2", RG, RGV, ROOT / "context-test", ROOT / "rules-unseen",
                ROOT / "range-measure"]
RECOGNITION_MD5 = "5d93779878661dc10d19aba6373cfaf1"
MODELS = ("gemma4-31b-cloud", "haiku-5.5-cloud")
CLASS_COUNTS = {("test", "rules"): (1577, 130, 1101), ("test", "rules_people3"): (1568, 139, 1101),
                ("val", "rules"): (1638, 109, 1061)}
SIGN_SPANS = {"test": 5, "val": 3}
GRAPH_NAME = {"single": "single", "rules": "A", "rules_people3": "B"}
SEED = 20261214


def fail(text):
    sys.exit("CONTROL FAILED, nothing measured: " + text)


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
if hashlib.md5((ROOT / "context-test" / "recognition.py").read_bytes()).hexdigest() != RECOGNITION_MD5:
    fail("context-test/recognition.py has not the md5 of the protocol")

# benchmark-4/empties.py up to its measures: its code gives the classes of test (A and B), unchanged
_src = (RG / "empties.py").read_text(encoding="utf-8")
_head = _src[:_src.index('\nfor stp in pr["models"]:')]
E = {"__file__": str(RG / "empties.py"), "__name__": "empties_head"}
_argv = sys.argv
exec(compile(_head, str(RG / "empties.py"), "exec"), E)
sys.argv = _argv
rr, run = E["rr"], E["run"]
vr = load("run_val_rules", RGV / "run_val_rules.py")

import criterion as C  # noqa: E402
import list_candidates  # noqa: E402

C.setup(run)
clean = E["clean"]
FIELDS = E["fields"]
SHORT = E["short"]
BY_ID = {f["id"]: f for f in FIELDS}
LAB2F = {f["label"]: f for f in FIELDS}
PEOPLE = [f for f in SHORT if f["group"] == "people"]
R = E["cfg"]["repetitions"]
OUT = io.StringIO()


def say(*a):
    print(*a, file=OUT)


def fmt(x, pct=False):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "n/a"
    return f"{100 * x:.1f}%" if pct else f"{x:.3f}"


def nanmean(xs):
    xs = [x for x in xs if not (isinstance(x, float) and math.isnan(x))]
    return sum(xs) / len(xs) if xs else float("nan")


# ---------------------------------------------------------------- annotations

def equivalences():
    """list_equivalences.csv, checked against the candidates of list_candidates.py."""
    rows = list(csv.DictReader(open(HERE / "list_equivalences.csv", newline="", encoding="utf-8")))
    cand = list_candidates.candidates()
    key = lambda r: (r["partition"], r["report"], r["field"], r["mention_a"], r["mention_b"])
    if sorted(map(key, rows)) != sorted(map(key, cand)):
        fail("the pairs of list_equivalences.csv are not the candidates of list_candidates.py")
    if any(r["same"] not in ("yes", "no") for r in rows):
        fail("list_equivalences.csv: a judgment is not yes or no")
    return rows


def annotations(part, rows, eq):
    """(report, field id) -> {"items": [[Value]], "distinct": set, "mentions": [Value], "sign_spans": [...]}"""
    same_pairs = defaultdict(list)
    diff_pairs = defaultdict(list)
    for r in eq:
        if r["partition"] != part:
            continue
        k = (r["report"], r["field"])
        a, b = run.norm_text(r["mention_a"]), run.norm_text(r["mention_b"])
        (same_pairs if r["same"] == "yes" else diff_pairs)[k].append((a, b))
    out, joins, sign_spans = {}, [], []
    for rep, row in rows.items():
        text = row["text"]
        per = defaultdict(list)
        for lab in json.loads(row["labels"]):
            f = LAB2F.get(lab["label"])
            if not f or f["type"] == "long_text" or not lab["text"].strip():
                continue
            neg = None
            if f["type"] == "amount":
                neg, around = C.label_negative(text, lab["start"], lab["end"], lab["text"])
                if around:
                    sign_spans.append((rep, f["id"], lab["text"], text[max(0, lab["start"] - 3):lab["end"] + 2]))
            per[f["id"]].append(C.Value(lab["text"], neg))
        for fid, vs in per.items():
            f = BY_ID[fid]
            if f["type"] != "list":
                out[(rep, fid)] = {"items": [vs], "distinct": frozenset(), "mentions": vs}
                continue
            groups = {}
            for v in vs:
                n = run.norm_text(v.text)
                if n:
                    groups.setdefault(n, []).append(v)
            par = {n: n for n in groups}

            def find(n):
                while par[n] != n:
                    n = par[n]
                return n
            for a, b in same_pairs.get((rep, fid), []):
                ra, rb = find(a), find(b)
                if ra != rb:
                    par[ra] = rb
                    joins.append((part, rep, fid, a, b))
            roots = sorted({find(n) for n in groups})
            idx = {r_: i for i, r_ in enumerate(roots)}
            items = [[] for _ in roots]
            for n, g in groups.items():
                items[idx[find(n)]].extend(g)
            distinct = set()
            for a, b in diff_pairs.get((rep, fid), []):
                ia, ib = idx[find(a)], idx[find(b)]
                if ia == ib:
                    fail(f"{part} {rep} {fid}: '{a}' and '{b}' judged different but joined in one group")
                distinct.add(frozenset((ia, ib)))
            out[(rep, fid)] = {"items": items, "distinct": frozenset(distinct), "mentions": vs}
    return out, joins, sign_spans


def unique_value(f, ann):
    return f["type"] != "list" and len({run.value(f, v.text) for v in ann["mentions"]}) == 1


def damaged(f, ann):
    if f["type"] == "date":
        return not any(C.full_date(v.text) for v in ann["mentions"])
    if f["type"] == "amount":
        return not any(re.search(r"\d", v.text) for v in ann["mentions"])
    return False


# ---------------------------------------------------------------- answers

def test_answers(m):
    samples = E["samples"]
    st, processed, fails = run.state_of(m, E["run_dir"], samples, E["cfg"], E["groups"])
    ans = defaultdict(dict)
    for config in run.CONFIGS:
        for (x, r), rec in run.read_answers(E["run_dir"], m, config, processed).items():
            ans[(x, config)][r] = rec["answers"]
    return ans


def val_answers(m):
    vr.set_model(m)
    ans = defaultdict(dict)
    for (s, c, r), rec in vr.done_of().items():
        ans[(s, c)][r] = rec["answers"]
    return ans


def raws(ans, s, c, f):
    return [a[rr.node_of(c, f)][f["id"]] for _, a in sorted(ans[(s, c)].items())]


def complete_in(ans, ids, *configs):
    return [s for s in ids if all(len(ans.get((s, c), {})) == R for c in configs)]


# ---------------------------------------------------------------- measures of one answer

def measure(f, raw, ann, report_norm):
    empty = run.value(f, raw) == ""
    m = {"empty": float(empty), "nonempty": float(not empty)}
    if ann is None:
        return m, 0
    items = C.returned_items(f, raw)
    s_map, l_map, removed = C.match(f, items, ann["items"], ann["distinct"])
    n_ann, n_ret = len(ann["items"]), len(items)
    for tag, mp in (("s", s_map), ("l", l_map)):
        k = len(mp)
        m[f"matched_{tag}"], m[f"n_ann"], m[f"n_ret"] = k, n_ann, n_ret
        m[f"recall_{tag}"] = k / n_ann
        m[f"support_{tag}"] = k / n_ret if n_ret else float("nan")
        unmatched = [x for i, x in enumerate(items) if i not in mp]
        inside = sum(1 for x in unmatched if run.norm_text(x).replace(" ", "") in report_norm)
        m[f"unm_in_{tag}"], m[f"unm_out_{tag}"] = inside, len(unmatched) - inside
        m[f"unm_in_share_{tag}"] = inside / n_ret if n_ret else float("nan")
        m[f"unm_out_share_{tag}"] = (len(unmatched) - inside) / n_ret if n_ret else float("nan")
        if f["type"] == "list":
            m[f"complete_{tag}"] = float(k == n_ann)
            m[f"exact_{tag}"] = float(k == n_ann and k == n_ret)
    if f["type"] == "amount":
        m["sign"] = float(any(C.sign_differs(f, x, v) for x in items for vs in ann["items"] for v in vs))
    return m, removed


# rows of the tables: (key, label, per-report numerator, pooled numerator, pooled denominator)
LABELLED_ROWS = [
    ("recall_s", "Recall, strict", "matched_s", "n_ann"),
    ("recall_l", "Recall, lenient", "matched_l", "n_ann"),
    ("support_s", "Support, strict", "matched_s", "n_ret"),
    ("support_l", "Support, lenient", "matched_l", "n_ret"),
    ("empty", "Empty answers", "empty", None),
    ("complete_s", "Lists complete, strict", "complete_s", None),
    ("complete_l", "Lists complete, lenient", "complete_l", None),
    ("exact_s", "Lists exact, strict", "exact_s", None),
    ("exact_l", "Lists exact, lenient", "exact_l", None),
    ("unm_in_share_s", "Returned without match, in the report, strict", "unm_in_s", "n_ret"),
    ("unm_out_share_s", "Returned without match, not in the report, strict", "unm_out_s", "n_ret"),
    ("unm_in_share_l", "Returned without match, in the report, lenient", "unm_in_l", "n_ret"),
    ("unm_out_share_l", "Returned without match, not in the report, lenient", "unm_out_l", "n_ret"),
    ("sign", "Amounts with the same value and a different sign", "sign", None),
]
UNLABELLED_ROWS = [("empty", "Empty answers", "empty", None), ("nonempty", "Non-empty answers", "nonempty", None)]


def per_report(M, pairs_by_report, c, key):
    """Mean over the repetitions of each pair, then over the pairs of the report, for each report."""
    out = {}
    for s, fs in pairs_by_report.items():
        v = nanmean([nanmean([a.get(key, float("nan")) for a in M[(s, c, fid)]]) for fid in fs])
        out[s] = v
    return out


def pooled(M, pairs, c, num, den):
    n = d = 0.0
    for s, fid in pairs:
        for a in M[(s, c, fid)]:
            if num not in a:
                continue
            n += a[num]
            d += a[den] if den else 1
    return n / d if d else float("nan")


def table(M, pairs, a, b, rows):
    by = defaultdict(list)
    for s, fid in pairs:
        by[s].append(fid)
    out = []
    for key, label, num, den in rows:
        xa, xb = per_report(M, by, a, key), per_report(M, by, b, key)
        both = [s for s in by if not (math.isnan(xa[s]) or math.isnan(xb[s]))]
        d = [xa[s] - xb[s] for s in both]
        lo, hi = run.bootstrap(d)
        out.append((label, len(both), nanmean([xa[s] for s in both]), nanmean([xb[s] for s in both]),
                    nanmean(d), lo, hi, pooled(M, pairs, a, num, den), pooled(M, pairs, b, num, den),
                    sum(len(M[(s, a, fid)]) for s, fid in pairs if any(num in x for x in M[(s, a, fid)]))))
    return out


def table_lines(title, rows, a, b, lines):
    A, B = GRAPH_NAME[a], GRAPH_NAME[b]
    lines += [f"#### {title}\n", f"| Measure | Reports | {A} | {B} | Difference {A} − {B} [95% CI] | Pooled {A} | "
              f"Pooled {B} | Answers |", "|---|---|---|---|---|---|---|---|"]
    for label, n, xa, xb, d, lo, hi, pa, pb, na in rows:
        if n == 0:
            continue
        lines.append(f"| {label} | {n} | {fmt(xa)} | {fmt(xb)} | {fmt(d)} [{fmt(lo)}, {fmt(hi)}] | {fmt(pa)} | "
                     f"{fmt(pb)} | {na} |")
    lines.append("")


# ---------------------------------------------------------------- controls of the criterion

def positive_controls(anns):
    rnd = random.Random(SEED)
    fails, robust, n = [], [], Counter()
    for part, A in anns.items():
        for (rep, fid), ann in A.items():
            f = BY_ID[fid]
            for j, vs in enumerate(ann["items"]):
                for v in vs:
                    variants = []
                    t = v.text
                    if f["type"] in ("text", "list"):
                        variants += [("upper", t.upper(), True), ("spaces", re.sub(r"\s+", " ", t), True),
                                     ("punctuation", re.sub(r"[^\w\s]", "", t), False)]
                    elif f["type"] == "date":
                        variants += [("upper", t.upper(), True), ("spaces", re.sub(r"\s+", " ", t), True)]
                        d = C.full_date(t)
                        if d:
                            variants += [("other format", d.strftime("%d %B %Y"), True),
                                         ("other format", d.strftime("%d/%m/%Y"), True)]
                    else:
                        a = C.amount(t)
                        if not a:
                            n["amount without a number, skipped"] += 1
                            continue
                        val, neg = a[0], bool(v.negative)
                        sgn = "-" if neg else ""
                        variants += [("pound", f"{sgn}£{val:,}", True), ("no separators", f"{sgn}{val}", True)]
                        if val == val.to_integral_value():
                            variants.append((".00", f"{sgn}{val}.00", True))
                        if neg:
                            variants.append(("brackets", f"({val:,})", True))
                    for name, x, required in variants:
                        raw = [x] if f["type"] == "list" else x
                        items = C.returned_items(f, raw)
                        s_map, l_map, _ = C.match(f, items, ann["items"], ann["distinct"])
                        ok_l = j in l_map.values()
                        ok_s = j in s_map.values()
                        n[(f["type"], name, "variants")] += 1
                        # the removal of punctuation is a robustness check, not required (PROTOCOL.md, Changes)
                        target = fails if required else robust
                        if not ok_l:
                            n[(f["type"], name, "lenient not matched")] += 1
                            target.append(("lenient", part, rep, fid, name, t, x))
                        if not ok_s:
                            n[(f["type"], name, "strict not matched")] += 1
                            if required:
                                fails.append(("strict", part, rep, fid, name, t, x))
            if f["type"] == "list":
                allm = [v.text for vs in ann["items"] for v in vs]
                rnd.shuffle(allm)
                raw = allm + [allm[0], allm[0].swapcase()]
                items = C.returned_items(f, raw)
                for tag, mp in zip(("strict", "lenient"), C.match(f, items, ann["items"], ann["distinct"])[:2]):
                    n[("list", "whole list shuffled, duplicated, mixed case", "variants")] += 1
                    if len(mp) != len(ann["items"]):
                        fails.append((tag, part, rep, fid, "whole list", len(mp), len(ann["items"])))
    return fails, robust, n


def negative_controls(anns):
    """Rejection rates (printed, not required) and the required cases."""
    rates = defaultdict(lambda: [0, 0])
    required = []
    for part, A in anns.items():
        keys = sorted(A)
        by_field = defaultdict(list)
        for k in keys:
            by_field[k[1]].append(k)
        for (rep, fid), ann in A.items():
            f = BY_ID[fid]
            for j, vs in enumerate(ann["items"]):
                v = vs[0]
                cases = []
                m = re.search(r"\d", v.text)
                if m:
                    d = str((int(m.group()) + 1) % 10)
                    cases.append(("one digit changed", v.text[:m.start()] + d + v.text[m.end():]))
                others = by_field[fid]
                k = others[(others.index((rep, fid)) + 1) % len(others)]
                if k != (rep, fid):
                    o = A[k]["mentions"][0].text
                    if all(run.value(f, o) != run.value(f, w.text) for w in ann["mentions"]):
                        cases.append(("other report", o))
                for name, x in cases:
                    raw = [x] if f["type"] == "list" else x
                    s_map, l_map, _ = C.match(f, C.returned_items(f, raw), ann["items"], ann["distinct"])
                    for tag, mp in (("strict", s_map), ("lenient", l_map)):
                        r_ = rates[(fid, name, tag)]
                        r_[1] += 1
                        r_[0] += int(not mp)
                if f["type"] == "amount":
                    a = C.amount(v.text)
                    if a and a[0] == 0:
                        rates[(fid, "zero, no sign to reverse", "skipped")][1] += 1
                    elif a:
                        x = f"{'' if v.negative else '-'}{a[0]}"
                        s_map, l_map, _ = C.match(f, [x], [[v]])
                        if s_map or l_map:
                            required.append(("sign reversed accepted", part, rep, fid, v.text, x))
            # one returned item, written in two forms that both correspond to one item: one match only
            if f["type"] == "list":
                for j, vs in enumerate(ann["items"]):
                    t = vs[0].text
                    two = [t, "The " + t]
                    items = C.returned_items(f, two)
                    for tag, mp in zip(("strict", "lenient"), C.match(f, items, [vs])[:2]):
                        if len(mp) > 1:
                            required.append(("one item matched twice", part, rep, fid, t, tag))
    return rates, required


def distinct_controls(anns, eq):
    """Every pair judged different by hand: the returned mention a, against the two items, matches only its own."""
    bad = []
    for r in eq:
        if r["same"] != "no":
            continue
        ann = anns[r["partition"]][(r["report"], r["field"])]
        f = BY_ID[r["field"]]
        for x, other in ((r["mention_a"], r["mention_b"]), (r["mention_b"], r["mention_a"])):
            own = next(i for i, vs in enumerate(ann["items"]) if any(v.text == x for v in vs))
            oth = next(i for i, vs in enumerate(ann["items"]) if any(v.text == other for v in vs))
            s_map, l_map, _ = C.match(f, [x], ann["items"], ann["distinct"])
            for tag, mp in (("strict", s_map), ("lenient", l_map)):
                if mp.get(0) != own:
                    bad.append((r["partition"], r["report"], r["field"], x, other, tag, mp))
    return bad


# ---------------------------------------------------------------- reproduction

def empties_lines(M_raw, ans, ids, g, cls):
    """The lines of benchmark-4/empties.py for one graph, from the answers read here."""
    lines = []
    for c in ("covered", "missed", "unlabelled"):
        pairs = [(s, f) for s in ids for f in SHORT if cls[(s, f["id"])] == c]
        es = [run.value(f, v) for x, f in pairs for v in raws(ans, x, "single", f)]
        eg = [run.value(f, v) for x, f in pairs for v in raws(ans, x, g, f)]
        hs = run.mean([run.entropy([run.value(f, v) for v in raws(ans, x, "single", f)]) for x, f in pairs])
        hg = run.mean([run.entropy([run.value(f, v) for v in raws(ans, x, g, f)]) for x, f in pairs])
        lines.append(f"{c:11s} {len(pairs):5d} | {100*sum(v=='' for v in es)/len(es):11.1f}% "
                     f"{100*sum(v=='' for v in eg)/len(eg):10.1f}% | {hs:8.3f} {hg:8.3f}")
    return lines


def empty_rows(ans, ids, configs):
    out = []
    for c in configs:
        done = complete_in(ans, ids, c)
        v = [run.value(f, y) for x in done for f in SHORT for y in raws(ans, x, c, f)]
        vp = [run.value(f, y) for x in done for f in PEOPLE for y in raws(ans, x, c, f)]
        out.append(f"| {c} | {len(done)} | {100 * sum(y == '' for y in v) / max(len(v), 1):.1f}% | "
                   f"{100 * sum(y == '' for y in vp) / max(len(vp), 1):.1f}% |")
    return out


# ---------------------------------------------------------------- main

def main():
    eq = equivalences()
    test_rows = E["rows"]
    val_rows = vr.val_rows()
    parts = {"test": test_rows, "val": val_rows}
    anns, joins, spans = {}, [], {}
    for p, rows in parts.items():
        anns[p], j, spans[p] = annotations(p, rows, eq)
        joins += j
        if len(spans[p]) != SIGN_SPANS[p]:
            fail(f"{p}: {len(spans[p])} labelled amounts with the sign outside the span, the protocol says {SIGN_SPANS[p]}")

    # classes
    test_ids = [s["id"] for s in E["samples"]]
    val_ids = list(val_rows)
    cls = {("test", g): {(s, fid): E["cls"][(g, s, fid)] for s in test_ids for fid in (f["id"] for f in SHORT)}
           for g in rr.GRAPHS}
    cls[("val", "rules")] = vr.classes(val_rows, val_ids)
    for k, exp in CLASS_COUNTS.items():
        got = Counter(cls[k].values())
        if (got["covered"], got["missed"], got["unlabelled"]) != exp:
            fail(f"classes {k}: {dict(got)}, the protocol says {exp}")
        if sum(got.values()) != 2808:
            fail(f"classes {k}: {sum(got.values())} pairs, not 2,808")
    for p, ids in (("test", test_ids), ("val", val_ids)):
        for s in ids:
            for f in SHORT:
                labelled = (s, f["id"]) in anns[p]
                for g in (rr.GRAPHS if p == "test" else ("rules",)):
                    if labelled != (cls[(p, g)][(s, f["id"])] != "unlabelled"):
                        fail(f"{p} {s} {f['id']}: labelled here and class {cls[(p, g)][(s, f['id'])]} disagree")

    # criterion
    pos_fails, robust, pos_n = positive_controls(anns)
    if pos_fails:
        fail(f"positive controls: {len(pos_fails)} variants not matched, first ones: {pos_fails[:10]}")
    rates, required = negative_controls(anns)
    if required:
        fail(f"negative controls: {required[:10]}")
    bad = distinct_controls(anns, eq)
    if bad:
        fail(f"a pair judged different by hand is joined again by a criterion: {bad[:10]}")

    report_norm = {}
    for p, rows in parts.items():
        for s, row in rows.items():
            report_norm[(p, s)] = run.norm_text(clean(row["text"])).replace(" ", "")

    lines = ["# Correspondence with the annotations: benchmark 4 and its validation replica\n",
             "Protocol in PROTOCOL.md. Model-free; nothing of the benchmarks is changed. Exploratory: no test, no "
             "correction; no figure is a measure of accuracy, because the annotations do not mark every value. The "
             "strict criterion is the main one; the lenient one is a sensitivity analysis. Recall: annotated items "
             "matched / annotated items. Support: returned items matched / returned items. Per report: mean over the "
             "10 repetitions of each pair, then over the pairs of the report, then over the reports; difference per "
             "report, 95% interval by paired bootstrap over the reports (run.bootstrap). Pooled: the share over all "
             "the answers together. Answers: the answers that enter the measure in the first configuration.\n",
             "All the controls of the protocol passed (out.txt).\n"]
    say("Controls")
    say(f"- md5 of context-test/recognition.py: {RECOGNITION_MD5} (as in the protocol)")
    say(f"- list_equivalences.csv: {len(eq)} pairs, the candidates of list_candidates.py; "
        f"{sum(r['same'] == 'yes' for r in eq)} marked same give {len(joins)} joins (a pair whose two mentions are "
        "already in one group through other pairs adds no join)")
    for k, exp in CLASS_COUNTS.items():
        say(f"- classes {k[0]} {GRAPH_NAME[k[1]]}: covered / missed / unlabelled {exp[0]} / {exp[1]} / {exp[2]}, "
            f"2,808 pairs: as in the protocol")
    say(f"- labelled amounts whose sign is outside the span: test {len(spans['test'])}, val {len(spans['val'])}")
    for p in spans:
        for rep, fid, t, ctx in spans[p]:
            say(f"    {p} {rep[:8]} {fid}: span {t!r}, report {ctx!r}")
    say("- positive controls, required: every variant matched by both criteria, except the removal of punctuation, "
        "a robustness check (PROTOCOL.md, Changes); counts (field type, variant, what):")
    for k_, v in sorted(pos_n.items(), key=str):
        say(f"    {k_}: {v}")
    n_punct = sum(v for k_, v in pos_n.items() if k_[1] == "punctuation" and k_[2] == "variants")
    say(f"- robustness, punctuation taken away: {n_punct} variants, {len(robust)} not matched by the lenient "
        "criterion (PROTOCOL.md, Changes):")
    for r_ in robust:
        say(f"    {r_[1]} {r_[2][:8]} {r_[3]}: {r_[5]!r} -> {r_[6]!r}")
    say("- negative controls required: sign reversed never accepted; one item written in two forms matched once; the "
        f"{sum(r['same'] == 'no' for r in eq)} pairs judged different never joined again: passed")
    say("- negative controls printed (share rejected; a value not rejected is not a proven false acceptance):")
    tot = defaultdict(lambda: [0, 0])
    for (fid, name, tag), (rej, n) in sorted(rates.items()):
        tot[(name, tag)][0] += rej
        tot[(name, tag)][1] += n
    for (name, tag), (rej, n) in sorted(tot.items()):
        if tag == "skipped":
            say(f"    labels equal to zero, left out of the required control of the sign: {n}")
            continue
        say(f"    {name}, {tag}: {rej}/{n} rejected ({100 * rej / n:.1f}%)")
    say("    per field:")
    for (fid, name, tag), (rej, n) in sorted(rates.items()):
        if tag != "skipped":
            say(f"      {fid}, {name}, {tag}: {rej}/{n}")

    for p in ("test", "val"):
        ids = test_ids if p == "test" else val_ids
        A = anns[p]
        uv = Counter(BY_ID[fid]["type"] for (s, fid), a in A.items() if unique_value(BY_ID[fid], a))
        dm = Counter(BY_ID[fid]["type"] for (s, fid), a in A.items() if damaged(BY_ID[fid], a))
        say(f"- {p}: labelled pairs {len(A)}; single-value pairs with one value {dict(uv)}; pairs with labels "
            f"damaged by OCR {dict(dm)}")

    lines_out_fields = []
    removed_total = Counter()
    for m in MODELS:
        for p in ("test", "val"):
            ids = test_ids if p == "test" else val_ids
            ans = test_answers(m) if p == "test" else val_answers(m)
            configs = ("single",) + (rr.GRAPHS if p == "test" else ("rules",))
            used = complete_in(ans, ids, *configs)
            # denominators and reproduction
            for c in configs:
                n = sum(len(raws(ans, s, c, f)) for s in complete_in(ans, ids, c) for f in SHORT)
                if n != 28080:
                    fail(f"{m} {p} {c}: {n} answers, not 28,080")
            if p == "test":
                rep_text = (RUN4 / "report" / f"{m}.md").read_text(encoding="utf-8")
                for g in rr.GRAPHS:
                    mm = re.search(rf"\| Mean entropy of the 26 short fields \| {g} \| (\d+) \|", rep_text)
                    if not mm or int(mm.group(1)) != len(complete_in(ans, ids, "single", g)):
                        fail(f"{m} test single vs {g}: reports differ from the report of benchmark 4")
                mm = re.search(r"\| People: mean entropy of its 7 fields \| rules_people3 \| (\d+) \|", rep_text)
                if not mm or int(mm.group(1)) != len(complete_in(ans, ids, *rr.GRAPHS)):
                    fail(f"{m} test A vs B: reports differ from the report of benchmark 4")
                for row in empty_rows(ans, ids, configs):
                    if row not in rep_text:
                        fail(f"{m} test: row {row} not in the table Empty values of benchmark 4")
                eo = (RG / "empties_out.txt").read_text(encoding="utf-8")
                blk = eo[eo.index(f"===== {m}"):]
                for g in rr.GRAPHS:
                    part = blk[blk.index(f"--- single vs {g}\n"):]
                    part = part[:part.index("share of the difference")]
                    for ln in empties_lines(None, ans, ids, g, {(s, fid): cls[("test", g)][(s, fid)]
                                                                 for s in ids for fid in (f["id"] for f in SHORT)}):
                        if ln not in part:
                            fail(f"{m} test {g}: line not in empties_out.txt: {ln}")
            else:
                rep_text = (RGV / "results" / m / "report.md").read_text(encoding="utf-8")
                mm = re.search(r"\| Mean entropy of the 26 short fields \| (\d+) \|", rep_text)
                if not mm or int(mm.group(1)) != len(used):
                    fail(f"{m} val: reports differ from the validation report")
                for row in empty_rows(ans, ids, configs):
                    if not any(l_.startswith(row) for l_ in rep_text.splitlines()):
                        fail(f"{m} val: row {row} not in the table Empty values of the validation report")
                for ln in empties_lines(None, ans, ids, "rules", cls[("val", "rules")]):
                    c, n_, e1, e2, hs, hg = ln.split()[0], ln.split()[1], *re.findall(r"[\d.]+%?", ln.split("|", 1)[1])
                    row = f"| {c} | {n_} | {e1} | {e2} | {hs} | {hg} |"
                    if not any(l_.startswith(row) for l_ in rep_text.splitlines()):
                        fail(f"{m} val: class row {row} not in the validation report")
            say(f"- {m} {p}: 28,080 answers per configuration; complete reports {len(used)}; reports, empty values "
                f"and class lines of the original reports reproduced")

            # measures
            M = {}
            for s in used:
                for f in SHORT:
                    ann = anns[p].get((s, f["id"]))
                    for c in configs:
                        vals = []
                        for raw in raws(ans, s, c, f):
                            mv, rem = measure(f, raw, ann, report_norm[(p, s)])
                            removed_total[(m, p, c)] += rem
                            vals.append(mv)
                        M[(s, c, f["id"])] = vals

            lines.append(f"## {m}, {'test (benchmark 4)' if p == 'test' else 'validation replica'}\n")
            comps = [("single", g) for g in configs[1:]] + ([tuple(rr.GRAPHS)] if p == "test" else [])
            for a, b in comps:
                if a == "single":
                    cl = cls[(p, b)]
                    klass = lambda s, fid: cl[(s, fid)]
                else:
                    ca, cb = cls[(p, a)], cls[(p, b)]
                    klass = lambda s, fid: ca[(s, fid)] if ca[(s, fid)] == cb[(s, fid)] else "changed"
                lines.append(f"### {GRAPH_NAME[a]} against {GRAPH_NAME[b]}\n")
                if a != "single":
                    ca, cb = cls[(p, a)], cls[(p, b)]
                    tr = Counter((ca[k], cb[k]) for k in ca if k[0] in used)
                    lines += ["Pairs by class in A (rows) and in B (columns):\n",
                              "| A \\ B | covered | missed | unlabelled |", "|---|---|---|---|"]
                    for x in ("covered", "missed", "unlabelled"):
                        lines.append(f"| {x} | " + " | ".join(str(tr[(x, y)]) for y in ("covered", "missed", "unlabelled")) + " |")
                    lines.append("")
                allp = [(s, f["id"]) for s in used for f in SHORT]
                lab = [k for k in allp if k in anns[p]]
                groups = [("Labelled pairs, all" + (" (classes of A and B together)" if a != "single" else ""), lab, LABELLED_ROWS),
                          ("Covered pairs" + (", same class in A and B" if a != "single" else ""),
                           [k for k in lab if klass(*k) == "covered"], LABELLED_ROWS),
                          ("Missed pairs" + (", same class in A and B" if a != "single" else ""),
                           [k for k in lab if klass(*k) == "missed"], LABELLED_ROWS),
                          ("Unlabelled pairs", [k for k in allp if k not in anns[p]], UNLABELLED_ROWS)]
                for title, pairs, rows_ in groups:
                    table_lines(f"{title} ({len(pairs)})", table(M, pairs, a, b, rows_), a, b, lines)
                sens = [("Sensitivity, labelled single-value pairs with one annotated value",
                         [k for k in lab if unique_value(BY_ID[k[1]], anns[p][k])]),
                        ("Sensitivity, labelled pairs without labels damaged by OCR (dates, amounts)",
                         [k for k in lab if not damaged(BY_ID[k[1]], anns[p][k])])]
                for title, pairs in sens:
                    table_lines(f"{title} ({len(pairs)})", table(M, pairs, a, b, LABELLED_ROWS[:4]), a, b, lines)

            # per group and per field, pooled, labelled pairs
            lines_out_fields.append(f"\n{m}, {p}: pooled over the labelled pairs (recall strict / lenient, support "
                                    f"strict / lenient, empty)")
            for unit, members in [("group " + g, [f for f in SHORT if f["group"] == g]) for g in E["groups"]] + \
                                 [("field " + f["id"], [f]) for f in SHORT]:
                pairs = [(s, f["id"]) for s in used for f in members if (s, f["id"]) in anns[p]]
                if not pairs:
                    continue
                cells = []
                for c in configs:
                    cells.append(f"{GRAPH_NAME[c]} {fmt(pooled(M, pairs, c, 'matched_s', 'n_ann'))} / "
                                 f"{fmt(pooled(M, pairs, c, 'matched_l', 'n_ann'))}, "
                                 f"{fmt(pooled(M, pairs, c, 'matched_s', 'n_ret'))} / "
                                 f"{fmt(pooled(M, pairs, c, 'matched_l', 'n_ret'))}, "
                                 f"{fmt(pooled(M, pairs, c, 'empty', None), True)}")
                lines_out_fields.append(f"  {unit} ({len(pairs)} pairs): " + "; ".join(cells))

    say("- lenient edges taken away because they would join again items judged different by hand: "
        + ", ".join(f"{m[:5]} {p} {GRAPH_NAME[c]} {v}" for (m, p, c), v in sorted(removed_total.items())))
    say("\nJoins of list mentions (list_equivalences.csv, same = yes):")
    for j in joins:
        say(f"  {j[0]} {j[1][:8]} {j[2]}: {j[3]!r} + {j[4]!r}")
    say("\nPer group and per field")
    for ln in lines_out_fields:
        say(ln)

    if snapshot() != BEFORE:
        fail("a file of the folders read changed during the run")
    say("\n- md5 of every file of the folders read: the same before and after")
    (HERE / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (HERE / "out.txt").write_text(OUT.getvalue(), encoding="utf-8")
    print(f"written {HERE / 'report.md'} and {HERE / 'out.txt'}")


if __name__ == "__main__":
    main()

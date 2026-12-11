#!/usr/bin/env python3
"""Split line test (PROTOCOL.md): how often the node split, answering line numbers with the prompt v4, points to the
lines of the labelled values of each field.

    python3 test_split_line.py --check        # no model: the lines before and after cleaning, the prompt, the graphs
    python3 test_split_line.py --pilot        # the pilot: gemma, 5 reports, 1 repetition (results/pilot, not analysed)
    python3 test_split_line.py                # the three models, or resumes them where they stopped
    python3 test_split_line.py --model gpt-oss-20b-cloud
    python3 test_split_line.py --report-only  # only writes report.md
    python3 test_split_line.py --hand         # draws the lines read by hand into other_classes.csv (never overwrites)

The node, its prompt and the numbering of the report are those of split-prompt-test/test_split.py with the prompt v4,
imported from it. The benchmark folder is only read. Ctrl+C once: no new run starts; twice: the runs in progress are
stopped.
"""
import argparse
import csv
import importlib.util
import json
import random
import re
import signal
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import yaml

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SEED = 20261130
REPS = 3
BOOT = 2000
HAND = 60
PILOT = {"model": "gemma4-31b-cloud", "reports": 5, "reps": 1}
MEDIUM_MODEL = "gpt-oss-20b-cloud"     # the variant with reasoning medium (PROTOCOL.md, Changes)
NEAR = 2
CLASSES = ("labelled", "same value", "years", "other field", "near", "other")
DISTANCES = ("1", "2", "3-5", ">5")
GRAPH_V4 = ROOT / "split-graph-test" / "graphs" / "haiku-5.5-cloud" / "split.yml"

_spec = importlib.util.spec_from_file_location("test_split", ROOT / "split-prompt-test" / "test_split.py")
ts = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ts)
run = ts.run
FINANCE = {f["id"] for f in run.load_fields()[1] if f["group"] == "finances"}   # the six fields of the years line


# ---------------------------------------------------------------- the lines of the values

def nonempty(text):
    """The offsets of the non-empty lines of a report (context-test/test_context.py)."""
    starts, pos = [], 0
    for line in text.split("\n"):
        if line.strip():
            starts.append(pos)
        pos += len(line) + 1
    return starts


def line_of(starts, offset):
    return max(i for i, s in enumerate(starts) if s <= offset)


def same_lines(text):
    """True when the non-empty lines before cleaning correspond one to one to the numbered lines after it."""
    return [run.clean(x) for x in text.split("\n") if x.strip()] == ts.lines_of(text)


def digits(s):
    """The integer parts of the numbers of a text, without separators of thousands."""
    return [m.group(3).split(".")[0].replace(",", "") for m in run.AMOUNT.finditer(s)]


def truth(text, labels, fields):
    """For a report: its numbered lines, the labelled lines of each field (numbered from 1), the fields of each
    labelled line, and the values of each field that lie on one line."""
    starts = nonempty(text)
    lines = ts.lines_of(text)
    byid = {f["label"]: f["id"] for f in fields}
    lab, owner, values = {}, {}, {}
    for l in labels:
        fid = byid.get(l["label"])
        if fid is None:
            continue
        a, b = l["start"], l["end"]          # without the spaces and line breaks at the edges of the label
        while a < b and text[a].isspace():
            a += 1
        while b > a and text[b - 1].isspace():
            b -= 1
        if a == b:
            continue
        first, last = line_of(starts, a) + 1, line_of(starts, b - 1) + 1
        for n in range(first, last + 1):
            lab.setdefault(fid, set()).add(n)
            owner.setdefault(n, set()).add(fid)
        if first == last:
            values.setdefault(fid, []).append(text[a:b])
    return {"lines": lines, "lab": lab, "owner": owner, "values": values}


YEAR = re.compile(r"\b(?:19\d\d|20\d\d)\b")


def is_years(line):
    """At least two different years between 1990 and 2030, and no other number of three or more digits."""
    years = {int(y) for y in YEAR.findall(line) if 1990 <= int(y) <= 2030}
    others = [d for d in (x.replace(",", "") for x in re.findall(r"\d[\d,]*", line))
              if len(d) >= 3 and not (d.isdigit() and 1990 <= int(d) <= 2030)]
    return len(years) >= 2 and not others


def has_value(line, fid, ftype, t):
    for v in t["values"].get(fid, []):
        if ftype == "amount":
            d = digits(v)
            if d and d[0] in digits(line):
                return True
        else:
            nv = run.norm_text(v)
            if nv and f" {nv} " in f" {run.norm_text(line)} ":
                return True
    return False


def classify(fid, ftype, n, t):
    """The class of the line n given for the field, and its distance from the nearest labelled line of the field
    (None when it is labelled, or when the field is not labelled in the report)."""
    labelled = t["lab"].get(fid, set())
    dist = min(abs(n - m) for m in labelled) if labelled else None
    if n in labelled:
        return "labelled", None
    if has_value(t["lines"][n - 1], fid, ftype, t):
        cls = "same value"
    elif fid in FINANCE and is_years(t["lines"][n - 1]):
        cls = "years"
    elif t["owner"].get(n):
        cls = "other field"
    elif dist is not None and dist <= NEAR:
        cls = "near"
    else:
        cls = "other"
    return cls, dist


def bucket(d):
    return "1" if d == 1 else "2" if d == 2 else "3-5" if d <= 5 else ">5"


# ---------------------------------------------------------------- runs

FATAL = threading.Event()
WRITE = threading.Lock()


def done_of(path):
    d = {}
    if path.exists():
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            d[(r["sample"], r["rep"])] = r["fields"]
    return d


def one(model, gpath, sample, rep, cfg, outdir, keys):
    text = ts.numbered(sample["text"])
    attempts = services = 0
    while not run.STOP.is_set() and not FATAL.is_set():
        answers, err, log, secs = run.execute(gpath, text, cfg.get("timeout", 1800))
        a = (answers or {}).get("split")
        if err is None and not (isinstance(a, dict) and set(a) == set(keys) and all(
                isinstance(v, list) and all(isinstance(n, int) and not isinstance(n, bool) for n in v)
                for v in a.values())):
            err = f"the answer of split has not the {len(keys)} keys as lists of numbers"
        with WRITE:
            with open(outdir / "split.log", "a", encoding="utf-8") as f:
                f.write(f"=== {sample['id']} rep {rep} {secs:.0f}s {err or 'ok'}\n{log}\n")
        if err is None:
            with WRITE:
                with open(outdir / "answers.jsonl", "a", encoding="utf-8") as f:
                    f.write(json.dumps({"sample": sample["id"], "rep": rep, "seconds": round(secs), "fields": a},
                                       ensure_ascii=False) + "\n")
            print(f"{model} {sample['id'][:8]} rep {rep}: ok in {secs:.0f}s", flush=True)
            return
        kind = run.kind_of(err)
        with WRITE:
            with open(outdir / "fails.csv", "a", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow([sample["id"], rep, kind, round(secs), err[:300]])
        print(f"{model} {sample['id'][:8]} rep {rep}: {kind}: {err[:200]}", flush=True)
        if kind == "interrupted":
            return
        if kind == "fatal":
            FATAL.set()
            return
        if kind == "service":
            services += 1
            if services > ts.SERVICE_RETRIES:
                return
            time.sleep(ts.SERVICE_PAUSE)
        else:
            attempts += 1
            if attempts >= cfg.get("attempts", 3):
                return


def write_graph(m, groups, fields, folder):
    gpath = HERE / "graphs" / folder / m["name"] / "split.yml"
    gpath.parent.mkdir(parents=True, exist_ok=True)
    g = ts.graph(m, groups, ts.prompt_of("v4", groups, fields), "v4", fields)
    gpath.write_text(yaml.dump(g, Dumper=run._Dumper, sort_keys=False, allow_unicode=True, width=120),
                     encoding="utf-8")
    chk = subprocess.run([run.A_GRAPH, "--check", str(gpath)], capture_output=True, text=True, cwd=run.BASE)
    if chk.returncode != 0:
        sys.exit(f"{gpath}: {chk.stdout}{chk.stderr}")
    return gpath


def execute(models, folder, order, reps, cfg, groups, fields, byid):
    keys = [f["id"] for f in fields]
    for m in models:
        outdir = HERE / "results" / folder / m["name"]
        outdir.mkdir(parents=True, exist_ok=True)
        gpath = write_graph(m, groups, fields, folder)
        done = done_of(outdir / "answers.jsonl")
        todo = [(s, r) for r in range(reps) for s in order if (s, r) not in done]
        print(f"== {m['name']}: {len(todo)} runs to do", flush=True)
        with ThreadPoolExecutor(cfg.get("parallel", 4)) as ex:
            for f in as_completed([ex.submit(one, m["name"], gpath, byid[s], r, cfg, outdir, keys) for s, r in todo]):
                f.result()
        if run.STOP.is_set() or FATAL.is_set():
            print("stopped: a fatal error, see fails.csv" if FATAL.is_set() else "stopped: run it again to resume")
            return False
    return True


# ---------------------------------------------------------------- report

def boot_ratio(pairs, rng):
    """95% interval of sum(num) / sum(den) by bootstrap over the reports: pairs is a list of (num, den), one per
    report."""
    pairs = [p for p in pairs if p[1]]
    if len(pairs) < 2:
        return float("nan"), float("nan")
    rs = []
    for _ in range(BOOT):
        d = [rng.choice(pairs) for _ in pairs]
        rs.append(sum(x for x, _ in d) / sum(y for _, y in d))
    rs.sort()
    return rs[int(0.025 * BOOT)], rs[int(0.975 * BOOT) - 1]


def pct(num, den):
    return f"{100 * num / den:.0f}%" if den else "-"


def ci(pairs, rng):
    lo, hi = boot_ratio(pairs, rng)
    return "-" if lo != lo else f"{100 * lo:.0f}–{100 * hi:.0f}%"


def measures(name, folder, truths, fields):
    """Everything report.md needs for one model: one entry per report, repetition and field."""
    ftype = {f["id"]: f["type"] for f in fields}
    rows = []
    for (s, rep), a in done_of(HERE / "results" / folder / name / "answers.jsonl").items():
        t = truths[s]
        for fid, nums in a.items():
            given = sorted(set(nums))
            inside = [n for n in given if 1 <= n <= len(t["lines"])]
            lab = t["lab"].get(fid, set())
            cls = [(n,) + classify(fid, ftype[fid], n, t) for n in inside]
            rows.append({"sample": s, "rep": rep, "field": fid, "labelled": bool(lab), "n_lab": len(lab),
                         "hit": len(lab & set(inside)), "given": len(given), "out": len(given) - len(inside),
                         "classes": cls})
    return rows


def per_report(rows, num, den):
    d = {}
    for r in rows:
        x = d.setdefault(r["sample"], [0, 0])
        x[0] += num(r)
        x[1] += den(r)
    return list(d.values())


def report(models, folder, truths, fields, groups, excluded):
    rng = random.Random(SEED)
    ver = subprocess.run([run.A_GRAPH, "--version"], capture_output=True, text=True).stdout.strip()
    short = [f for f in fields if f["type"] != "long_text"]
    long_ = [f for f in fields if f["type"] == "long_text"]
    L = ["# Split line test\n",
         f"a-graph: {ver}. Prompt of split: v4, the same for every model. Reports: {len(truths)} of 108"
         f"{' (left out, lines not one to one after cleaning: ' + ', '.join(excluded) + ')' if excluded else ''}. "
         f"Repetitions: {REPS}. Protocol: PROTOCOL.md."
         f"{' Variant: reasoning medium instead of low, everything else as in report.md.' if folder == 'medium' else ''}\n",
         "Found: the field labelled in the report, and at least one labelled line given. Coverage: labelled lines "
         "given / labelled lines. Empty: no line given for a labelled field. Shares over the pairs of report and "
         f"repetition; intervals at 95% by bootstrap over the reports ({BOOT} draws, seed {SEED}).\n",
         "Classes of the lines given for a labelled field, each line in the first class it fits: labelled; same "
         "value (a labelled value of the field of the same report, on a line not labelled for it); years (six fields "
         "of finances only: the line with the years of the columns); other field (labelled for another field); near "
         f"(at most {NEAR} lines from a labelled line of the field); other. Distance: from the nearest labelled line "
         "of the field, for the lines not labelled. Numbers that are not lines of the report are counted apart.\n"]
    for m in models:
        name = m["name"]
        out = HERE / "results" / folder / name
        if not (out / "answers.jsonl").exists():
            continue
        rows = measures(name, folder, truths, fields)
        done = {(r["sample"], r["rep"]) for r in rows}
        complete = {s for s in truths if all((s, k) in done for k in range(REPS))}
        never = sorted(s for s in truths if not any((s, k) in done for k in range(REPS)))
        fails = list(csv.reader(open(out / "fails.csv", encoding="utf-8"))) if (out / "fails.csv").exists() else []
        kinds = {}
        for f in fails:
            kinds[f[2]] = kinds.get(f[2], 0) + 1
        answers = [json.loads(x) for x in open(out / "answers.jsonl", encoding="utf-8")]
        secs = [a["seconds"] for a in answers]
        blank = sum(1 for a in answers if not any(a["fields"].values()))
        L.append(f"## {name}\n")
        L.append(f"Runs completed: {len(done)}/{len(truths) * REPS}. Reports with all the repetitions: "
                 f"{len(complete)}/{len(truths)}. Reports never completed: {len(never)}"
                 f"{' (' + ', '.join(x[:8] for x in never) + ')' if never else ''}. Failed attempts: "
                 f"{', '.join(f'{v} {k}' for k, v in sorted(kinds.items())) or '0'}. Mean seconds per run: "
                 f"{sum(secs) / len(secs):.0f}. Answers with no line for any of the 28 fields: {blank}/{len(answers)}."
                 "\n")
        lab_rows = [r for r in rows if r["labelled"]]
        L.append("### Each field\n")
        L.append("| Field | Pairs | Found | Coverage | Empty |\n|---|---|---|---|---|")
        for f in short + long_:
            rs = [r for r in lab_rows if r["field"] == f["id"]]
            if not rs:
                L.append(f"| {f['id']} | 0 | - | - | - |")
                continue
            found = per_report(rs, lambda r: r["hit"] > 0, lambda r: 1)
            cov = per_report(rs, lambda r: r["hit"], lambda r: r["n_lab"])
            emp = per_report(rs, lambda r: r["given"] == 0, lambda r: 1)
            L.append(f"| {f['id']} | {len(rs)} | {pct(*map(sum, zip(*found)))} ({ci(found, rng)}) | "
                     f"{pct(*map(sum, zip(*cov)))} | {pct(*map(sum, zip(*emp)))} ({ci(emp, rng)}) |")
        L.append("\n### Classes of the lines given, labelled fields\n")
        L.append("| Group | Lines | " + " | ".join(CLASSES) + " | Out of the report | Distance " +
                 " | ".join(DISTANCES) + " |")
        L.append("|---|---|" + "---|" * (len(CLASSES) + 1 + len(DISTANCES)))
        sets = [(gr, [f["id"] for f in short if f["group"] == gr]) for gr in groups] + \
               [("all short", [f["id"] for f in short]), ("long texts", [f["id"] for f in long_])]
        for gr, ids in sets:
            rs = [r for r in lab_rows if r["field"] in ids]
            tot = sum(len(r["classes"]) for r in rs)
            cells = []
            for c in CLASSES:
                pr = per_report(rs, lambda r, c=c: sum(x[1] == c for x in r["classes"]), lambda r: len(r["classes"]))
                cells.append(f"{pct(*map(sum, zip(*pr)))} ({ci(pr, rng)})" if pr else "-")
            dist = [bucket(x[2]) for r in rs for x in r["classes"] if x[2] is not None]
            cells.append(str(sum(r["out"] for r in rs)))
            cells += [pct(sum(d == b for d in dist), len(dist)) for b in DISTANCES]
            L.append(f"| {gr} | {tot} | " + " | ".join(cells) + " |")
        L.append("\n### Lines given for fields not labelled in the report\n")
        L.append("| Group | Pairs | With lines | Lines | years | other field | other |\n|---|---|---|---|---|---|---|")
        for gr, ids in sets:
            rs = [r for r in rows if not r["labelled"] and r["field"] in ids]
            cl = [x[1] for r in rs for x in r["classes"]]
            L.append(f"| {gr} | {len(rs)} | {sum(r['given'] > 0 for r in rs)} | {len(cl)} | " +
                     " | ".join(pct(cl.count(c), len(cl)) for c in ("years", "other field", "other")) + " |")
        L.append("\n### Overlap between repetitions\n")
        L.append("Lines given in both / lines given in either, for each pair of repetitions of the reports with all "
                 "the repetitions, mean over the pairs (a pair where neither gives a line counts 1).\n")
        L.append("| Group | Overlap |\n|---|---|")
        given = {}
        for r in rows:
            given[(r["sample"], r["rep"], r["field"])] = {x[0] for x in r["classes"]}
        for gr, ids in sets:
            ov = []
            for s in sorted(complete):
                reps = [set().union(*(given[(s, k, fid)] for fid in ids)) for k in range(REPS)]
                for i in range(REPS):
                    for j in range(i + 1, REPS):
                        u = reps[i] | reps[j]
                        ov.append(len(reps[i] & reps[j]) / len(u) if u else 1.0)
            L.append(f"| {gr} | {run.mean(ov):.2f} |")
        L.append("")
    (HERE / ("report.md" if folder == "main" else f"report-{folder}.md")).write_text("\n".join(L), encoding="utf-8")
    print(f"written {HERE / ('report.md' if folder == 'main' else f'report-{folder}.md')}")


# ---------------------------------------------------------------- reading by hand

def hand(models, truths, fields):
    """Draws, for each model, up to HAND lines of the class other and of the class years (distinct triples of
    report, field and line over the repetitions), with the seed, into other_classes.csv."""
    path = HERE / "other_classes.csv"
    if path.exists():
        sys.exit(f"{path} exists: it is never overwritten")
    rng = random.Random(SEED)
    out = []
    for m in models:
        if not (HERE / "results" / "main" / m["name"] / "answers.jsonl").exists():
            continue
        rows = measures(m["name"], "main", truths, fields)
        for rule in ("other", "years"):
            items = sorted({(r["sample"], r["field"], x[0], x[2]) for r in rows if r["labelled"]
                            for x in r["classes"] if x[1] == rule})
            for s, fid, n, d in sorted(rng.sample(items, min(HAND, len(items)))):
                t = truths[s]
                near = min(t["lab"][fid], key=lambda k: abs(k - n))
                out.append([m["name"], rule, s, fid, n, t["lines"][n - 1], d, near, t["lines"][near - 1],
                            " | ".join(t["values"].get(fid, [])), ""])
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["model", "rule", "sample", "field", "line", "text", "distance", "nearest_labelled_line",
                    "nearest_labelled_text", "labelled_values_on_one_line", "hand"])
        w.writerows(out)
    print(f"written {path}: {len(out)} lines")


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="no model: lines, prompt and graphs")
    ap.add_argument("--pilot", action="store_true", help=f"the pilot: {PILOT}")
    ap.add_argument("--model", nargs="+", help="only these models of benchmark_config.yml")
    ap.add_argument("--report-only", action="store_true")
    ap.add_argument("--hand", action="store_true", help="draws the lines read by hand into other_classes.csv")
    ap.add_argument("--medium", action="store_true",
                    help=f"the variant: {MEDIUM_MODEL} with reasoning medium (results/medium, report-medium.md)")
    args = ap.parse_args()
    cfg = run.load_config()
    every = list(cfg["models"])
    if args.model:
        unknown = set(args.model) - {m["name"] for m in every}
        if unknown:
            sys.exit(f"{', '.join(sorted(unknown))}: not models of benchmark_config.yml")
    groups, fields = run.load_fields()
    samples = run.load_samples(cfg)
    with open(run.BASE / cfg["dataset"]["path"], newline="", encoding="utf-8") as f:
        labels = {Path(r["document_path"]).stem: json.loads(r["labels"]) for r in csv.DictReader(f)}
    excluded = sorted(s["id"] for s in samples if not same_lines(s["text"]))
    byid = {s["id"]: s for s in samples if s["id"] not in excluded}
    truths = {s: truth(x["text"], labels[s], fields) for s, x in byid.items()}
    order = sorted(byid)
    random.Random(SEED).shuffle(order)

    if args.check:
        system = yaml.safe_load(open(GRAPH_V4, encoding="utf-8"))["resources"]["prompts"][0]["content"]["system"]
        print(f"reports: {len(samples)}; lines not one to one after cleaning: {len(excluded)} {excluded}")
        print(f"prompt v4 identical to {GRAPH_V4.relative_to(ROOT)}: {ts.prompt_of('v4', groups, fields) == system}")
        nlab = sum(len(v) for t in truths.values() for v in t["lab"].values())
        print(f"labelled lines (field, line): {nlab}; pairs of report and labelled field: "
              f"{sum(len(t['lab']) for t in truths.values())}")
        for m in every:
            print(f"graph {write_graph(m, groups, fields, 'check').relative_to(HERE)}: a-graph --check ok")
        return
    if args.hand:
        hand(every, truths, fields)
        return
    if args.pilot:
        if not args.report_only:
            signal.signal(signal.SIGINT, run.on_interrupt)
            execute([m for m in every if m["name"] == PILOT["model"]], "pilot", order[:PILOT["reports"]],
                    PILOT["reps"], cfg, groups, fields, byid)
        out = HERE / "results" / "pilot" / PILOT["model"]
        n = len(done_of(out / "answers.jsonl"))
        print(f"pilot: {n}/{PILOT['reports'] * PILOT['reps']} runs; see {out}/split.log for the tokens")
        return
    if args.medium:
        # the variant: gpt-oss alone, with reasoning medium instead of low; everything else as in the main test
        medium = [dict(m, node={**m["node"], "reasoning": "medium"}) for m in every if m["name"] == MEDIUM_MODEL]
        if not args.report_only:
            signal.signal(signal.SIGINT, run.on_interrupt)
            execute(medium, "medium", order, REPS, cfg, groups, fields, byid)
        report(medium, "medium", truths, fields, groups, excluded)
        return
    models = [m for m in every if not args.model or m["name"] in args.model]
    if not args.report_only:
        signal.signal(signal.SIGINT, run.on_interrupt)
        execute(models, "main", order, REPS, cfg, groups, fields, byid)
    report(every, "main", truths, fields, groups, excluded)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Context test: how many lines around a value an agent needs to recognize it, correctly and stably (PROTOCOL.md).

a-graph is the instrument. The node measured is the agent of a group of the graph split of benchmark 2, exactly as in
split_fixed (run.graph_split_fixed: same prompt, same model settings); only what it receives changes. Every run of
a-graph receives a condition (report, group, window) as its message; the input utility window.py builds the text and
saves the labelled values, clean.py cleans the text as in the benchmark, the agent answers, and the output utility
score.py scores the answer. This script draws the conditions, runs them and writes the report.

    agraph_test /usr/bin/python3 test_context.py            # the three models, or resumes where it stopped
    python3 test_context.py --model gemma4-31b-cloud        # one model only (Ollama: no key of Anthropic needed)
    python3 test_context.py --pilot                         # the pilot with gemma (results/pilot, not analysed)
    python3 test_context.py --report-only                   # only writes report.md
    agraph_test /usr/bin/python3 test_context.py --second   # the second run: results-2, graphs-2, report-2.md
    python3 test_context.py --medium --pilot                # gpt-oss at reasoning medium, the pilot (results-medium/pilot)
    python3 test_context.py --medium                        # gpt-oss at reasoning medium: results-medium, graphs-medium,
                                                            # report-medium.md (PROTOCOL.md, "Changes", 1 December 2026)

Results in results/<model>/runs.jsonl (one line per run: the condition, the scores and, from the second run on, the
whole answer of the agent), runs.log, fails.csv; graphs in graphs/<model>/<group>.yml; the report in report.md. The
second run (--second, PROTOCOL.md, "Changes", 29 November 2026) repeats the same conditions in results-2/, graphs-2/
and report-2.md, and leaves the files of the first run as they are. Ctrl+C once: no new run starts; twice: the runs
in progress are stopped. The benchmark folder is only read.
"""
import argparse
import csv
import importlib.util
import json
import random
import signal
import statistics as st
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import yaml

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
BENCH = HERE.parent / "benchmark-1-2"
HERE_REL = Path("..") / HERE.name            # the paths of the utilities are relative to the folder of run.py
SEED = 20261128
DOCS = 30                                    # reports per field at most
WINDOWS = (0, 1, 2, 5, 10)                   # lines above and below the value; None is the whole report
CONTROL = 5                                  # the negative control: this window without the lines of the value
REPS = 3
SHARE = 0.95                                 # the minimal context reaches this share of the rate with the whole report
BOOT = 4000
SERVICE_RETRIES = 10
SERVICE_PAUSE = 30
FOLDER = Path(tempfile.gettempdir()) / "a-graph-doc"
RESULTS, GRAPHS, REPORT = HERE / "results", HERE / "graphs", HERE / "report.md"   # --second: results-2 and so on
VARIANTS = {"gpt-oss-20b-cloud": ("gpt-oss-20b-cloud", None),        # name: (model of benchmark_config.yml,
            "gemma4-31b-cloud": ("gemma4-31b-cloud", None),          #        reasoning instead of its own, or None)
            "haiku-5.5-cloud": ("haiku-5.5-cloud", None),
            "gpt-oss-20b-cloud-medium": ("gpt-oss-20b-cloud", "medium")}  # only with --medium
MAIN = ("gpt-oss-20b-cloud", "gemma4-31b-cloud", "haiku-5.5-cloud")
MEDIUM = "gpt-oss-20b-cloud-medium"
PILOT = {"model": "gemma4-31b-cloud", "docs": 2, "reps": 1}        # results/pilot: checks, not analysed
                                                                   # (--medium: the model is MEDIUM)

_spec = importlib.util.spec_from_file_location("run", BENCH / "run.py")
run = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(run)
sys.path.insert(0, str(HERE))
import recognition  # noqa: E402
FIELDS = {f["id"]: f for f in run.load_fields()[1]}


# ---------------------------------------------------------------- conditions

def nonempty(text):
    """The offsets of the non-empty lines of a report."""
    starts, pos = [], 0
    for line in text.split("\n"):
        if line.strip():
            starts.append(pos)
        pos += len(line) + 1
    return starts


def line_of(starts, offset):
    return max(i for i, s in enumerate(starts) if s <= offset)


def draw(groups, fields, docs_per_field):
    """The sample of PROTOCOL.md: for every short field, up to docs_per_field reports among those where it is labelled,
    and one labelled occurrence in each, drawn with SEED. Returns the field-report pairs and the conditions."""
    cfg = run.load_config()
    csv.field_size_limit(10 ** 9)
    with open(BENCH / cfg["dataset"]["path"], newline="", encoding="utf-8") as f:
        rows = {Path(r["document_path"]).stem: r for r in csv.DictReader(f)}
    rng = random.Random(SEED)
    pairs = []
    for fd in fields:
        if fd["type"] == "long_text":
            continue
        cands = sorted(s for s, r in rows.items() if any(l["label"] == fd["label"] for l in json.loads(r["labels"])))
        for s in sorted(rng.sample(cands, min(docs_per_field, len(cands)))):
            text = rows[s]["text"]
            occ = sorted((l for l in json.loads(rows[s]["labels"]) if l["label"] == fd["label"]),
                         key=lambda l: l["start"])
            o = rng.choice(occ)
            starts = nonempty(text)
            span = [line_of(starts, o["start"]), line_of(starts, max(o["start"], o["end"] - 1))]
            pairs.append({"field": fd["id"], "group": fd["group"], "type": fd["type"], "sample": s,
                          "label": text[o["start"]:o["end"]], "span": span})
    conds = []
    for p in pairs:
        for k in WINDOWS:
            conds.append({"sample": p["sample"], "group": p["group"], "k": k, "span": p["span"],
                          "targets": [{"id": p["field"], "type": p["type"], "label": p["label"]}]})
    whole = {}
    for p in pairs:                       # the whole report: one condition per report and group, for all its fields
        whole.setdefault((p["sample"], p["group"]), []).append({"id": p["field"], "type": p["type"], "label": p["label"]})
    for (s, gr), targets in sorted(whole.items()):
        conds.append({"sample": s, "group": gr, "k": None, "span": None, "targets": targets})
    for p in pairs:                       # the negative control, unless the value is also on another line of it
        if not in_control(rows[p["sample"]]["text"], p):
            conds.append({"sample": p["sample"], "group": p["group"], "k": CONTROL, "span": p["span"], "control": True,
                          "targets": [{"id": p["field"], "type": p["type"], "label": p["label"]}]})
    for c in conds:
        c["identity"] = c["group"] in run.GROUPS_WITH_IDENTITY
    return pairs, conds


def in_control(text, p):
    """True when the labelled value is also found on the lines of the negative control: there it can be recognized
    legitimately, so the pair has no control."""
    lines = [x for x in text.split("\n") if x.strip()]
    first, last = p["span"]
    rest = [lines[i] for i in range(max(0, first - CONTROL), min(len(lines), last + CONTROL + 1)) if not first <= i <= last]
    return recognition.status(run, p["type"], rest, p["label"]) == "recognized" or \
        run.norm_text(p["label"]) in run.norm_text(" ".join(rest))


def key(cond, rep):
    k = [cond["sample"], cond["group"], cond["k"], cond["span"], [t["id"] for t in cond["targets"]], rep]
    return json.dumps(k + ["control"] if cond.get("control") else k)


# ---------------------------------------------------------------- graphs and runs

def entry_of(cfg, name):
    model, reasoning = VARIANTS[name]
    e = next(m for m in cfg["models"] if m["name"] == model)
    return e if reasoning is None else {**e, "node": {**e["node"], "reasoning": reasoning}}


def graph(entry, groups, fields, gr):
    g = run.graph_split_fixed(entry, groups, fields, gr)
    g["passport"]["adl"]["name"] = f"realkie-context-{gr}"
    g["passport"]["adl"]["description"] = (f"The agent {gr} of split alone, on a window of the report around one "
                                           "labelled value (context test)")
    g["utilities"] = [
        {"id": "window", "transport": "stdio", "command": "python3",
         "args": [str(HERE_REL / "window.py"), run.load_config()["dataset"]["path"]], "timeout": 60},
        run.UTILITY_CLEAN,
        {"id": "score", "transport": "stdio", "command": "python3",
         "args": [str(HERE_REL / "score.py"), "run.py"], "timeout": 60}]
    node = g["graph"]["nodes"][0]
    node["message"]["input"]["utility"] = ["window", "clean"]
    node["message"]["output"]["utility"] = "score"
    return g


FATAL = threading.Event()
WRITE = threading.Lock()
FAILED = [0]                                 # failed attempts in this call of the script, for the progress lines
PROGRESS = 100                               # a progress line every so many runs


def repair(path):
    """Takes away a last line left incomplete by a stop while it was written (power cut, killed process), so that the
    file can be read and the run is done again. Returns the number of characters taken away."""
    if not path.exists():
        return 0
    data = path.read_bytes()
    if not data or data.endswith(b"\n"):
        return 0
    keep = data[:data.rfind(b"\n") + 1]
    path.write_bytes(keep)
    return len(data) - len(keep)


def one(name, gpath, cond, rep, cfg, outdir):
    attempts = services = 0
    while not run.STOP.is_set() and not FATAL.is_set():
        answers, err, log, secs = run.execute(gpath, json.dumps(cond, ensure_ascii=False), cfg.get("timeout", 1800))
        res = (answers or {}).get(cond["group"])
        if err is None and isinstance(res, str):
            try:
                res = json.loads(res)
            except json.JSONDecodeError:
                pass
        if err is None and not (isinstance(res, dict) and set(res.get("scores", {})) == {t["id"] for t in cond["targets"]}):
            err = "the output of score.py is not the scores of the targets"
        with WRITE:
            with open(outdir / "runs.log", "a", encoding="utf-8") as f:
                f.write(f"=== {key(cond, rep)} {secs:.0f}s {err or 'ok'}\n{log}\n")
        if err is None:
            with WRITE:
                with open(outdir / "runs.jsonl", "a", encoding="utf-8") as f:
                    f.write(json.dumps({"key": key(cond, rep), "sample": cond["sample"], "group": cond["group"],
                                        "k": cond["k"], "control": bool(cond.get("control")), "rep": rep,
                                        "seconds": round(secs), "scores": res["scores"],
                                        "answer": res["answer"]},
                                       ensure_ascii=False) + "\n")
            return
        kind = run.kind_of(err)
        with WRITE:
            FAILED[0] += 1
            with open(outdir / "fails.csv", "a", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow([key(cond, rep), kind, round(secs), err[:300]])
        print(f"{name} {cond['sample'][:8]} {cond['group']} k={cond['k']} rep {rep}: {kind}: {err[:160]}", flush=True)
        if kind == "interrupted":
            return
        if kind == "fatal":
            FATAL.set()
            return
        if kind == "service":
            services += 1
            if services > SERVICE_RETRIES:
                return
            time.sleep(SERVICE_PAUSE)
        else:
            attempts += 1
            if attempts >= cfg.get("attempts", 3):
                return


def done_of(path):
    d = {}
    if path.exists():
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            d[r["key"]] = r
    return d


def execute(name, folder, conds, reps, cfg, groups, fields):
    outdir = RESULTS / folder
    outdir.mkdir(parents=True, exist_ok=True)
    entry = entry_of(cfg, name)
    paths = {}
    for gr in groups:
        gpath = GRAPHS / folder / f"{gr}.yml"
        gpath.parent.mkdir(parents=True, exist_ok=True)
        gpath.write_text(yaml.dump(graph(entry, groups, fields, gr), Dumper=run._Dumper, sort_keys=False,
                                   allow_unicode=True, width=120), encoding="utf-8")
        chk = subprocess.run([run.A_GRAPH, "--check", str(gpath)], capture_output=True, text=True, cwd=run.BASE)
        if chk.returncode != 0:
            sys.exit(f"{gpath}: {chk.stdout}{chk.stderr}")
        paths[gr] = gpath
    cut = repair(outdir / "runs.jsonl")
    if cut:
        print(f"   runs.jsonl: an incomplete last line ({cut} characters) taken away; that run is done again", flush=True)
    done = done_of(outdir / "runs.jsonl")
    jobs = [(c, r) for c in conds for r in range(reps) if key(c, r) not in done]
    random.Random(SEED).shuffle(jobs)                       # the order of PROTOCOL.md, the same when resumed
    print(f"== {folder}: {len(done)} runs already done, {len(jobs)} to do", flush=True)
    t0, n = time.time(), 0
    with ThreadPoolExecutor(cfg.get("parallel", 4)) as ex:
        for f in as_completed([ex.submit(one, name, paths[c["group"]], c, r, cfg, outdir) for c, r in jobs]):
            f.result()
            n += 1
            if n % PROGRESS == 0 or n == len(jobs):
                secs = time.time() - t0
                left = len(jobs) - n
                print(f"   {n}/{len(jobs)} finished in {secs / 60:.0f} min, {left} left, about "
                      f"{secs / n * left / 60:.0f} min to go; failed attempts so far: {FAILED[0]} "
                      f"({time.strftime('%H:%M')})", flush=True)
    for p in FOLDER.glob("context-*.json"):      # left by attempts that failed before score.py
        p.unlink()


# ---------------------------------------------------------------- report

def rescore(fid, sc):
    """The score of an answer with the current version of the criterion (recognition.VERSION), from the answer and
    the label saved by score.py: the runs need not be repeated when the criterion changes."""
    f = FIELDS[fid]
    s = recognition.status(run, f["type"], sc["answer"], sc["label"], fid)
    out = {**sc, "status": s, "criterion": recognition.VERSION}
    out.pop("sign_differs", None)
    if f["type"] == "amount" and s == "recognized":
        out["sign_differs"] = recognition.sign_differs(run, sc["answer"], sc["label"])
    return out


def boot(per_doc, rng):
    if not per_doc:
        return (float("nan"), float("nan"))
    means = sorted(st.mean(rng.choice(per_doc) for _ in per_doc) for _ in range(BOOT))
    return means[int(0.025 * BOOT)], means[int(0.975 * BOOT) - 1]


def report(names, pairs, conds, groups, fields):
    ftype = {f["id"]: f for f in fields}
    by_field = {}
    for p in pairs:
        by_field.setdefault(p["field"], []).append(p)
    ver = subprocess.run([run.A_GRAPH, "--version"], capture_output=True, text=True).stdout.strip()
    L = ["# Context test\n",
         f"a-graph: {ver}. Criterion of recognition: version {recognition.VERSION} (recognition.py). Protocol: PROTOCOL.md. Seed {SEED}; up to {DOCS} reports per field; windows "
         f"{', '.join(map(str, WINDOWS))} lines and the whole report; {REPS} repetitions.\n",
         "Recognized, empty, wrong: share of the answers, mean over the reports of the field. CI: 95% bootstrap over "
         "the reports. Entropy: mean over the reports of the entropy of the answers of the repetitions (bits, "
         f"Miller-Madow, values normalized as in the benchmark). Minimal context: the smallest window whose rate of "
         f"recognition reaches {SHARE:.0%} of the rate with the whole report; none when no window reaches it; "
         "undefined when the whole report gives 0. The rows \"without the value\" are the negative control: the "
         f"window of {CONTROL} lines without the lines of the value, on the reports where the value is on no other line "
         "of it; there an answer should not be recognized.\n"]
    for name in names:
        runs = done_of(RESULTS / name / "runs.jsonl")
        res = {}                                            # (field, sample, k) -> [score of each repetition]
        for r in runs.values():
            for fid, sc in r["scores"].items():
                sc = rescore(fid, sc)
                res.setdefault((fid, r["sample"], "control" if r.get("control") else r["k"]), []).append(sc)
        expected = len(conds) * REPS   # the negative control included
        fp = RESULTS / name / "fails.csv"
        fails = list(csv.reader(open(fp))) if fp.exists() else []
        L.append(f"## {name}\n")
        L.append(f"Runs completed: {len(runs)}/{expected}. Failed attempts: {len(fails)}.\n")
        L.append("| Field | Reports | Window | Recognized | CI | Empty | Wrong | Entropy | Sign differs |")
        L.append("|---|---|---|---|---|---|---|---|---|")
        minimal = {}
        for fid, ps in by_field.items():
            f = ftype[fid]
            rng = random.Random(SEED)
            rates = {}
            for k in list(WINDOWS) + [None, "control"]:
                rec, emp, wro, ent, sign = [], [], [], [], 0
                for p in ps:
                    scs = res.get((fid, p["sample"], k), [])
                    if len(scs) < REPS:
                        continue
                    rec.append(sum(s["status"] == "recognized" for s in scs) / len(scs))
                    emp.append(sum(s["status"] == "empty" for s in scs) / len(scs))
                    wro.append(sum(s["status"] == "wrong" for s in scs) / len(scs))
                    ent.append(run.entropy([run.value(f, s["answer"]) if isinstance(s["answer"], (str, list)) else ""
                                            for s in scs]))
                    sign += sum(bool(s.get("sign_differs")) for s in scs)
                lo, hi = boot(rec, rng)
                if k == "control" and not rec:
                    continue
                rates[k] = st.mean(rec) if rec else None
                cell = lambda xs: f"{100 * st.mean(xs):.0f}%" if xs else "-"
                label = "whole" if k is None else f"{CONTROL} without the value" if k == "control" else k
                L.append(f"| {fid} | {len(rec)} | {label} | {cell(rec)} | "
                         + (f"{100 * lo:.0f}–{100 * hi:.0f}%" if rec else "-")
                         + f" | {cell(emp)} | {cell(wro)} | {run.mean(ent):.3f} | "
                         + (str(sign) if f["type"] == "amount" else "-") + " |")
            ref = rates.get(None)
            if ref is None:
                minimal[fid] = "-"
            elif ref == 0:
                minimal[fid] = "undefined"
            else:
                minimal[fid] = next((str(k) for k in WINDOWS if rates.get(k) is not None and rates[k] >= SHARE * ref),
                                    "none")
        L.append("\nMinimal context (lines above and below the value):\n")
        L.append("| Field | Minimal context |")
        L.append("|---|---|")
        for fid, m in minimal.items():
            L.append(f"| {fid} | {m} |")
        L.append("")
    REPORT.write_text("\n".join(L), encoding="utf-8")
    print(f"written {REPORT}")


def check_criterion(pairs):
    """The control of the criterion of recognition, without models: on every pair, variants of the labelled value that
    must be recognized (upper case; punctuation taken away; spaces and new lines collapsed) and wrong values that must
    not (one digit changed, for a value with digits; the value of the same field in another report of the sample, for a
    value without digits). Writes criterion_check.md."""
    import re
    by = {}
    for p in pairs:
        by.setdefault(p["field"], []).append(p)
    rows, tot = [], {"valid": [0, 0], "wrong": [0, 0]}
    for fid, ps in by.items():
        valid = wrong = nv = nw = 0
        for i, p in enumerate(ps):
            lab = p["label"]
            for v in (lab.upper(), re.sub(r"[^\w\s]", "", lab), " ".join(lab.split())):
                nv += 1
                valid += recognition.status(run, p["type"], v, lab, fid) == "recognized"
            bad = []
            ds = [m.start() for m in re.finditer(r"\d", lab)]
            if ds:                                          # one digit changed
                j = ds[-1]
                bad.append(lab[:j] + str((int(lab[j]) + 1) % 10) + lab[j + 1:])
            if p["type"] != "amount":
                ls = [m.start() for m in re.finditer(r"[A-Za-z]", lab)]
                if ls:                                      # one letter changed, away from the OCR confusions
                    j = ls[-1]
                    c = lab[j]
                    n = "x" if c.lower() not in "xy" else "q"
                    bad.append(lab[:j] + (n.upper() if c.isupper() else n) + lab[j + 1:])
                others = [q["label"] for q in ps[i + 1:] + ps[:i] if run.norm_text(q["label"]) != run.norm_text(lab)]
                bad += others[:1]                           # the value of the same field in another report
            if fid in recognition.PEOPLE:                   # another first initial
                m = re.search(r"\b([A-Za-z])[A-Za-z]*\.?\s+\S+\s*$", lab.split(",")[0])
                if m:
                    c = m.group(1)
                    bad.append(lab[:m.start(1)] + ("Q" if c.upper() != "Q" else "Z") + lab[m.start(1) + 1:])
            if fid in recognition.ROLES:                    # a wider role
                bad.append("Vice " + lab)
            for b in bad:
                nw += 1
                wrong += recognition.status(run, p["type"], b, lab, fid) == "wrong"
        rows.append((fid, valid, nv, wrong, nw))
        tot["valid"][0] += valid; tot["valid"][1] += nv
        tot["wrong"][0] += wrong; tot["wrong"][1] += nw
    pct = lambda a, b: f"{100 * a / b:.1f}%" if b else "-"
    L = ["# Control of the criterion of recognition\n",
         f"Criterion: version {recognition.VERSION}. No model is called. Valid variants of each labelled value (upper "
         "case; punctuation taken away; spaces and new lines collapsed) must be recognized. Wrong values must be judged "
         "wrong: one digit changed; for values that are not amounts, one letter changed and the value of the same "
         "field in another report of the sample; for people, another first initial; for roles, the role preceded by "
         "\"Vice\". The pairs are those of the test.\n",
         "| Field | Valid variants recognized | Wrong values rejected |", "|---|---|---|"]
    for fid, v, nv, w, nw in rows:
        L.append(f"| {fid} | {v}/{nv} ({pct(v, nv)}) | {w}/{nw} ({pct(w, nw)}) |")
    L.append(f"| all | {tot['valid'][0]}/{tot['valid'][1]} ({pct(*tot['valid'])}) | "
             f"{tot['wrong'][0]}/{tot['wrong'][1]} ({pct(*tot['wrong'])}) |")
    (HERE / "criterion_check.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"written {HERE / 'criterion_check.md'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", nargs="+", choices=list(VARIANTS), help="only these models")
    ap.add_argument("--pilot", action="store_true", help=f"the pilot: {PILOT}")
    ap.add_argument("--report-only", action="store_true")
    ap.add_argument("--check-criterion", action="store_true", help="only the control of the criterion, no model")
    ap.add_argument("--second", action="store_true",
                    help="the second run, which saves the whole answers: results-2, graphs-2, report-2.md")
    ap.add_argument("--medium", action="store_true",
                    help=f"gpt-oss at reasoning medium only ({MEDIUM}): results-medium, graphs-medium, report-medium.md")
    args = ap.parse_args()
    if args.second and args.medium:
        sys.exit("--second and --medium are separate runs: give one of them")
    if args.medium and args.model and set(args.model) != {MEDIUM}:
        sys.exit(f"--medium runs {MEDIUM} only")
    global RESULTS, GRAPHS, REPORT
    if args.second:
        RESULTS, GRAPHS, REPORT = HERE / "results-2", HERE / "graphs-2", HERE / "report-2.md"
    if args.medium:
        RESULTS, GRAPHS, REPORT = HERE / "results-medium", HERE / "graphs-medium", HERE / "report-medium.md"
    cfg = run.load_config()
    groups, fields = run.load_fields()
    if args.pilot:
        model = MEDIUM if args.medium else PILOT["model"]
        pairs, conds = draw(groups, fields, PILOT["docs"])
        signal.signal(signal.SIGINT, run.on_interrupt)
        execute(model, "pilot", conds, PILOT["reps"], cfg, groups, fields)
        runs = done_of(RESULTS / "pilot" / "runs.jsonl")
        sts = [sc["status"] for r in runs.values() for sc in r["scores"].values()]
        print(f"pilot of {model}: {len(runs)}/{len(conds) * PILOT['reps']} runs; statuses "
              f"{ {s: sts.count(s) for s in sorted(set(sts))} }; see {(RESULTS / 'pilot').relative_to(HERE)}/runs.jsonl. "
              "Not analysed.")
        return
    pairs, conds = draw(groups, fields, DOCS)
    if args.check_criterion:
        check_criterion(pairs)
        return
    names = [MEDIUM] if args.medium else args.model or list(MAIN)
    if not args.report_only:
        signal.signal(signal.SIGINT, run.on_interrupt)
        for name in names:
            execute(name, name, conds, REPS, cfg, groups, fields)
            if run.STOP.is_set() or FATAL.is_set():
                print("stopped: a fatal error, see fails.csv" if FATAL.is_set() else "stopped: run it again to resume")
                break
    report([n for n in VARIANTS if (RESULTS / n / "runs.jsonl").exists()], pairs, conds, groups, fields)


if __name__ == "__main__":
    main()

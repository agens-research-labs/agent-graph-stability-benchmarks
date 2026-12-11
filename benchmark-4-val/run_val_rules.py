#!/usr/bin/env python3
"""Single node against graph A of benchmark 4 on the validation partition, gemma and Haiku, calls alternated
(10 December 2026; Haiku added the same day, before any run).

On the test partition graph A (the graph of the keyword rules, benchmark-4/) is more stable than the single node and
leaves more values empty. The rules were corrected on those reports. This script runs both configurations, unchanged,
on the 108 reports of val.csv, alternating their calls, and asks whether a lower entropy and more empty values are
still found together. Protocol in README.md.

    python3 run_val_rules.py --check                          # no model: graphs, utilities, val.csv, order, controls
    agraph_test /usr/bin/python3 run_val_rules.py             # gemma, then Haiku; or resumes them
    python3 run_val_rules.py --model gemma4-31b-cloud         # one model only (gemma: no key of Anthropic needed)
    python3 run_val_rules.py --report-only                    # no model: the controls, then results/<model>/report.md

The graphs are those kept with the run of benchmark 4 of 4 December 2026, and a-graph runs in the kept folder, so the
kept utilities are used. The runs, the checks of the answers and the measures are those of benchmark-4/run_rules.py and
benchmark-1-2/run.py, imported read-only. Ctrl+C once: no new run starts; twice: the runs in progress are stopped.
"""
import argparse
import csv
import fcntl
import hashlib
import importlib.util
import json
import math
import os
import random
import re
import subprocess
import sys
import threading
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from statistics import median

import yaml

sys.dont_write_bytecode = True
csv.field_size_limit(sys.maxsize)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RG = ROOT / "benchmark-4"
RUN4 = RG / "results" / "run_2026-12-04_14-18-03"        # benchmark 4 (paper name)
KEPT = RUN4 / "kept"
CWD = KEPT / "rules-graph"                               # the folder where a-graph runs (kept: old folder name)
VAL = ROOT / "rules-unseen" / "data" / "val.csv"
VAL_MD5 = "25bd41cb33da365bf369541365c1206a"
TEST = ROOT / "benchmark-1-2" / "data" / "test.csv"
MODELS = ("gemma4-31b-cloud", "haiku-5.5-cloud")
PRICES = {"gemma4-31b-cloud": (0.14, 0.40), "haiku-5.5-cloud": (0.10, 0.50)}   # dollars per million tokens (CLAUDE.md)
CONFIGS = ("single", "rules")
SEED = 20261210
MODEL = OUT = None                                       # the model in progress and its folder: set_model


def set_model(m):
    global MODEL, OUT
    MODEL, OUT = m, HERE / "results" / m
    FATAL.clear()
    IN_A_ROW.update({"400": 0, "service": 0})
AGENT_RULES = {"identity": ["identity"], "addresses": ["addresses"], "people": ["people", "identity"],
               "finances": ["finances", "identity"], "texts": ["texts"]}       # benchmark-4/empties.py, graph A


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


published = load("published_metadata", RG / "published_metadata.py").published
rr = load("run_rules", RG / "run_rules.py")
run = rr.run
rules = load("rules_kept", CWD / "utilities" / "rules.py")
clean = load("clean_kept", KEPT / "realkie-containment" / "utilities" / "clean.py").clean
CFG = rr.load_config()
GROUPS, FIELDS = rr.load_fields()
SHORT = [f for f in FIELDS if f["type"] != "long_text"]
LONG = [f for f in FIELDS if f["type"] == "long_text"]
PEOPLE = [f for f in SHORT if f["group"] == "people"]
R = CFG["repetitions"]


# ---------------------------------------------------------------- data, graphs, order

def rows_of(path):
    """id -> row, in the order of the CSV (the order of the samples of the benchmark)."""
    with open(path, newline="", encoding="utf-8") as f:
        return {Path(r["document_path"]).stem: r for r in csv.DictReader(f)}


def val_rows():
    if hashlib.md5(VAL.read_bytes()).hexdigest() != VAL_MD5:
        sys.exit(f"{VAL}: md5 differs from {VAL_MD5}")
    val, test = rows_of(VAL), rows_of(TEST)
    if len(val) != 108 or set(val) & set(test):
        sys.exit(f"val.csv: {len(val)} reports, {len(set(val) & set(test))} also in test.csv")
    return val


def graphs():
    """The kept graphs of the model, checked: equal to those of benchmark-4/graphs/, every file of their utilities in the
    kept folder, a-graph --check passed (it does not check the files of the utilities, so they are checked here)."""
    problems, paths = [], {}
    env = {**os.environ, "ANTHROPIC_API_KEY": os.environ.get("ANTHROPIC_API_KEY") or "placeholder-for-check"}
    for c in CONFIGS:
        kept = CWD / "graphs" / MODEL / f"{c}.yml"
        # the kept graph holds the folder names of the run; benchmark-4/graphs/ the names of the paper
        old = kept.read_text(encoding="utf-8")
        for a, b in {"realkie-containment": "benchmark-1-2", "benchmark-v4": "benchmark-3", "rules-graph": "benchmark-4"}.items():
            old = old.replace(a, b)
        if published(old, kept) != (RG / "graphs" / MODEL / f"{c}.yml").read_text(encoding="utf-8"):
            problems.append(f"{c}: the kept graph differs from benchmark-4/graphs/{MODEL}/{c}.yml")
        g = yaml.safe_load(kept.read_text(encoding="utf-8"))
        for u in g.get("utilities", []):
            for a in u.get("args", []):
                if a.endswith(".py") and not (CWD / a).is_file():
                    problems.append(f"{c}: the utility {u['id']}: {a} does not exist in {CWD}")
        chk = subprocess.run([run.A_GRAPH, "--check", str(kept)], capture_output=True, text=True, cwd=CWD, env=env)
        if chk.returncode != 0:
            problems.append(f"{c}: a-graph --check: {chk.stdout}{chk.stderr}")
        paths[c] = kept
    if problems:
        sys.exit("the graphs are not those of benchmark 4:\n  " + "\n  ".join(problems))
    return paths


def order_of(ids):
    """The 1,080 pairs (report, repetition) shuffled with SEED; each gives two runs one after the other, single and
    graph A, in an order drawn with the same generator."""
    rnd = random.Random(SEED)
    pairs = [(s, r) for s in sorted(ids) for r in range(1, R + 1)]
    rnd.shuffle(pairs)
    jobs = []
    for s, r in pairs:
        first = rnd.choice(CONFIGS)
        jobs += [(s, first, r), (s, CONFIGS[1 - CONFIGS.index(first)], r)]
    return jobs


# ---------------------------------------------------------------- files of the run

def repair(path):
    """Takes away a last line left incomplete by a stop while it was written. Returns the characters taken away."""
    if not path.exists():
        return 0
    data = path.read_bytes()
    if not data or data.endswith(b"\n"):
        return 0
    keep = data[:data.rfind(b"\n") + 1]
    path.write_bytes(keep)
    return len(data) - len(keep)


def done_of():
    """(report, configuration, repetition) -> the record of answers.jsonl (the last line of a key wins)."""
    out = {}
    f = OUT / "answers.jsonl"
    for line in (f.read_text(encoding="utf-8").splitlines() if f.exists() else []):
        r = json.loads(line)
        out[(r["sample"], r["config"], r["rep"])] = r
    return out


FAILS_HEADER = ["sample", "config", "rep", "kind", "attempt", "seconds", "reason"]


def fails_of():
    f = OUT / "fails.csv"
    return run.read_csv(f) if f.exists() else []


def keep_or_compare():
    """At the first start this script and the version of a-graph are kept in kept/; at every resume they are compared,
    and a difference stops it: a run never mixes two versions."""
    kept = OUT / "kept"
    version = subprocess.run([run.A_GRAPH, "--version"], capture_output=True, text=True).stdout.strip()
    me = Path(__file__).resolve().read_bytes()
    if not kept.exists():
        kept.mkdir(parents=True)
        (kept / "run_val_rules.py").write_bytes(me)
        (kept / "a-graph-version.txt").write_text(version + "\n", encoding="utf-8")
        return
    changed = []
    if (kept / "run_val_rules.py").read_bytes() != me:
        changed.append("run_val_rules.py")
    if (kept / "a-graph-version.txt").read_text(encoding="utf-8").strip() != version:
        changed.append(f"a-graph ({(kept / 'a-graph-version.txt').read_text(encoding='utf-8').strip()} -> {version})")
    if changed:
        sys.exit(f"these differ from those of the run in progress, kept in {kept.relative_to(HERE)}: {changed}")


# ---------------------------------------------------------------- runs

FATAL = threading.Event()
WRITE = threading.Lock()
IN_A_ROW = {"400": 0, "service": 0}
CREDIT = re.compile(r"credit balance|billing|payment|insufficient (credit|funds|balance)", re.I)


class Progress:
    def __init__(self, total, todo):
        self.total, self.done, self.ok, self.failed = total, total - todo, 0, 0
        self.t0 = time.time()
        self.lock = threading.Lock()

    def step(self, ok):
        with self.lock:
            if ok:
                self.ok += 1
                self.done += 1
            else:
                self.failed += 1
            secs = time.time() - self.t0
            left = self.total - self.done
            eta = f"{left * secs / self.ok / 60:.0f} min" if self.ok else "-"
            return f"{self.done}/{self.total} runs, {left} left, about {eta}; failed attempts {self.failed}"


def one(job, pos, gpaths, text, tries, progress):
    s, c, r = job
    services = 0
    while not run.STOP.is_set() and not FATAL.is_set():
        started = time.time()
        answers, err, log, secs = run.execute(gpaths[c], text, CFG.get("timeout", 1800))
        if err is None:
            err = rr.check_answers(c, answers, GROUPS, FIELDS)
        with WRITE:
            with open(OUT / "agraph.log", "a", encoding="utf-8") as f:
                f.write(f"==== {s} {c} rep {r} | {'ERROR ' + err if err else 'ok'} | {secs:.1f}s\n{log}\n")
            if err is None:
                with open(OUT / "answers.jsonl", "a", encoding="utf-8") as f:
                    f.write(json.dumps({"sample": s, "config": c, "rep": r, "pos": pos, "started": round(started, 1),
                                        "seconds": round(secs, 1), "answers": answers}, ensure_ascii=False) + "\n")
                IN_A_ROW["400"] = IN_A_ROW["service"] = 0
        if err is None:
            print(f"{progress.step(True)} | {s[:8]} {c} rep {r} ok in {secs:.0f}s", flush=True)
            return
        kind = run.kind_of(err)
        with WRITE:
            # as run.py, and as val-windows/run_val.py after 10 December 2026: the message about the credit is only in
            # the JSON lines of the log; many 400 in a row, or many errors of the service in a row, stop everything
            IN_A_ROW["400"] = IN_A_ROW["400"] + 1 if run.is_400(err) else 0
            IN_A_ROW["service"] = IN_A_ROW["service"] + 1 if kind == "service" else 0
            if (run.is_400(err) and CREDIT.search(log or "")) or IN_A_ROW["400"] >= run.FATAL_400:
                kind = "fatal"
            if IN_A_ROW["service"] >= run.SERVICE_OUTAGE:
                kind = "outage"
            attempt = 0
            if kind == "model":
                tries[job] += 1
                attempt = tries[job]
            if kind != "interrupted":
                new = not (OUT / "fails.csv").exists()
                with open(OUT / "fails.csv", "a", newline="", encoding="utf-8") as f:
                    w = csv.writer(f)
                    if new:
                        w.writerow(FAILS_HEADER)
                    w.writerow([s, c, r, kind, attempt, f"{secs:.1f}", err[:300]])
        print(f"{progress.step(False)} | {s[:8]} {c} rep {r}: {kind}: {err[:200]}", flush=True)
        if kind == "interrupted":
            return
        if kind in ("fatal", "outage"):
            FATAL.set()
            return
        if kind == "service":
            services += 1
            if services > run.SERVICE_RETRIES:
                return
            for _ in range(run.SERVICE_PAUSE):
                if run.STOP.is_set():
                    return
                time.sleep(1)
        elif tries[job] >= CFG.get("attempts", 3):
            return


def execute(val, model):
    set_model(model)
    gpaths = graphs()
    OUT.mkdir(parents=True, exist_ok=True)
    keep_or_compare()
    for p in (OUT / "answers.jsonl", OUT / "fails.csv", OUT / "agraph.log"):
        cut = repair(p)
        if cut:
            print(f"{p.name}: an incomplete last line ({cut} characters) taken away; its run is done again", flush=True)
    run.BASE = CWD                    # run.execute starts a-graph in run.BASE
    jobs = order_of(val)
    done = done_of()
    tries = Counter((r["sample"], r["config"], int(r["rep"])) for r in fails_of() if r["kind"] == "model")
    todo = [(i, j) for i, j in enumerate(jobs) if j not in done and tries[j] < CFG.get("attempts", 3)]
    abandoned = sum(1 for j in jobs if j not in done and tries[j] >= CFG.get("attempts", 3))
    max_a = CFG.get("attempts", 3)
    print(f"== {MODEL}: {len(todo)} runs to do of {len(jobs)}"
          + (f", {abandoned} abandoned after {max_a} failed attempts" if abandoned else ""), flush=True)
    progress = Progress(len(jobs), len(todo))
    with ThreadPoolExecutor(CFG.get("parallel", 4)) as ex:
        futures = [ex.submit(one, j, i, gpaths, val[j[0]]["text"], tries, progress) for i, j in todo]
        for f in as_completed(futures):
            f.result()
    if run.STOP.is_set() or FATAL.is_set():
        print("stopped: a fatal error or an outage of the service, see fails.csv" if FATAL.is_set()
              else "stopped: run it again to resume", flush=True)
        return False
    return True


# ---------------------------------------------------------------- measures

W = lambda s: " " + " ".join(re.findall(r"\w+", s.lower())) + " "     # benchmark-4/empties.py


def vals(ans, s, c, f):
    return [run.value(f, a[rr.node_of(c, f)][f["id"]]) for _, a in sorted(ans[(s, c)].items())]


def raw(ans, s, c, f):
    return [a[rr.node_of(c, f)][f["id"]] for _, a in sorted(ans[(s, c)].items())]


def complete_in(ans, ids, *configs):
    return [s for s in ids if all(len(ans.get((s, c), {})) == R for c in configs)]


def comparisons(ans, ids):
    """The rows of graph A of the table "Single node against the graphs" of the report of benchmark 4
    (benchmark-4/run_rules.py, write_report), without Holm."""
    used = complete_in(ans, ids, *CONFIGS)

    def compare(label, fn):
        xa = [fn(s, "single") for s in used]
        xb = [fn(s, "rules") for s in used]
        d = [p - q for p, q in zip(xa, xb) if not (math.isnan(p) or math.isnan(q))]
        lo, hi = run.bootstrap(d)
        return [label, len(used), run.mean(xa), run.mean(xb), run.mean(d), lo, hi,
                sum(v > 1e-12 for v in d), sum(v < -1e-12 for v in d), run.sign_test(d)]

    group_mean = lambda fs: (lambda s, c: run.mean([run.entropy(vals(ans, s, c, f)) for f in fs]))
    rows = [compare("Mean entropy of the 26 short fields", group_mean(SHORT))]
    for gr in GROUPS:
        fs = [f for f in SHORT if f["group"] == gr]
        rows.append(compare(f"Group {gr}: mean entropy of its {len(fs)} fields", group_mean(fs)))
    for f in LONG:
        rows.append(compare(f"{f['id']}: text dispersion (1 - ROUGE-L)",
                            lambda s, c, f=f: run.dispersion(raw(ans, s, c, f))))
    return rows


def row_text(r):
    return (f"| {r[0]} | rules | {r[1]} | {run.f3(r[2])} | {run.f3(r[3])} | {run.f3(r[4])} | "
            f"[{run.f3(r[5])}, {run.f3(r[6])}] | {r[7]}/{r[8]} | {r[9]:.3g} |")


def empties(ans, ids):
    """The rows of the table "Empty values" of the report of benchmark 4: per configuration, its complete samples."""
    out = {}
    for c in CONFIGS:
        done = complete_in(ans, ids, c)
        v = [y for x in done for f in SHORT for y in vals(ans, x, c, f)]
        vp = [y for x in done for f in PEOPLE for y in vals(ans, x, c, f)]
        out[c] = (len(done), 100 * sum(y == "" for y in v) / max(len(v), 1),
                  100 * sum(y == "" for y in vp) / max(len(vp), 1))
    return out


def classes(rows, ids):
    """benchmark-4/empties.py for graph A: every report x short field covered, missed or unlabelled."""
    lab2f = {f["label"]: f for f in FIELDS}
    cls = {}
    for s in ids:
        L = clean(rows[s]["text"]).splitlines()
        need = defaultdict(set)
        for lab in json.loads(rows[s]["labels"]):
            f = lab2f.get(lab["label"])
            if f and f["type"] != "long_text" and W(lab["text"]).strip():
                need[f["id"]].add(W(lab["text"]))
        for f in SHORT:
            agent = rr.node_of("rules", f)
            idx = set().union(*(rules.select(L, k) for k in AGENT_RULES[agent]))
            txt = W("\n".join(L[i] for i in sorted(idx)))
            vs = need.get(f["id"])
            if not vs:
                cls[(s, f["id"])] = "unlabelled"
            else:
                hit = [v in txt for v in vs]
                cls[(s, f["id"])] = "covered" if (all(hit) if f["type"] == "list" else any(hit)) else "missed"
    return cls


def class_lines(ans, ids, cls):
    """The block "single vs rules" of benchmark-4/empties_out.txt, with its numbers kept for the report."""
    used = complete_in(ans, ids, *CONFIGS)
    lines, nums, summed = [], {}, {}
    for c in ("covered", "missed", "unlabelled"):
        pairs = [(s, f) for s in used for f in SHORT if cls[(s, f["id"])] == c]
        summed[c] = sum(run.entropy(vals(ans, x, "single", f)) - run.entropy(vals(ans, x, "rules", f)) for x, f in pairs)
        es = [v for x, f in pairs for v in vals(ans, x, "single", f)]
        eg = [v for x, f in pairs for v in vals(ans, x, "rules", f)]
        hs = run.mean([run.entropy(vals(ans, x, "single", f)) for x, f in pairs])
        hg = run.mean([run.entropy(vals(ans, x, "rules", f)) for x, f in pairs])
        e1, e2 = 100 * sum(v == '' for v in es) / len(es), 100 * sum(v == '' for v in eg) / len(eg)
        nums[c] = (len(pairs), e1, e2, hs, hg)
        lines.append(f"{c:11s} {len(pairs):5d} | {e1:11.1f}% {e2:10.1f}% | {hs:8.3f} {hg:8.3f}")
    tot = sum(summed.values())
    shares = {c: 100 * v / tot for c, v in summed.items()}
    lines.append("share of the difference single minus graph, summed over all pairs: "
                 + ", ".join(f"{c} {v:.1f}%" for c, v in shares.items()))
    xs, xg = [], []
    for s in used:
        fs = [f for f in SHORT if cls[(s, f["id"])] == "covered"]
        if not fs:
            continue
        xs.append(run.mean([run.entropy(vals(ans, s, "single", f)) for f in fs]))
        xg.append(run.mean([run.entropy(vals(ans, s, "rules", f)) for f in fs]))
    d = [a - b for a, b in zip(xs, xg)]
    lo, hi = run.bootstrap(d)
    cov = (len(d), run.mean(xs), run.mean(xg), run.mean(d), lo, hi, sum(v > 1e-12 for v in d),
           sum(v < -1e-12 for v in d), run.sign_test(d))
    lines.append(f"covered only, per sample: samples {cov[0]}  single {cov[1]:.3f}  graph {cov[2]:.3f}  "
                 f"diff {cov[3]:.3f} [{cov[4]:.3f}, {cov[5]:.3f}]  more/less stable {cov[6]}/{cov[7]}  "
                 f"p signs {cov[8]:.3g}")
    return lines, nums, shares, cov


def test_measures():
    """The measures on the saved answers of benchmark 4 (the model in progress, single and rules), checked against its report and
    empties_out.txt. Stops at the first difference."""
    test = rows_of(TEST)
    ids = list(test)
    processed = run.read_csv(RUN4 / "rules_graph" / "output" / MODEL / "processed.csv")
    ans = defaultdict(dict)
    for c in CONFIGS:
        for (x, r), rec in run.read_answers(RUN4, MODEL, c, processed).items():
            ans[(x, c)][r] = rec["answers"]
    report = (RUN4 / "report" / f"{MODEL}.md").read_text(encoding="utf-8").splitlines()
    problems = []
    comps = comparisons(ans, ids)
    for r in comps:
        t = row_text(r)
        if not any(line.startswith(t + " ") for line in report):
            problems.append(f"row not in the report of benchmark 4: {t}")
    emp = empties(ans, ids)
    for c, (n, a, b) in emp.items():
        t = f"| {c} | {n} | {a:.1f}% | {b:.1f}% |"
        if t not in report:
            problems.append(f"row not in the table Empty values of benchmark 4: {t}")
    lines, nums, shares, cov = class_lines(ans, ids, classes(test, ids))
    block = "\n".join(lines)
    eo = (RG / "empties_out.txt").read_text(encoding="utf-8")
    part = eo[eo.index(f"===== {MODEL}"):]
    part = part[part.index("--- single vs rules\n"):part.index("--- single vs rules_people3")]
    if block not in part:
        problems.append(f"the block single vs rules differs from empties_out.txt:\n{block}")
    if problems:
        sys.exit("CONTROL FAILED, nothing measured:\n  " + "\n  ".join(problems))
    return {"comps": comps, "emp": emp, "nums": nums, "shares": shares, "cov": cov}


def tokens():
    """Input and output tokens per configuration, from the log of a-graph (every attempt, failed ones included)."""
    t = {c: [0, 0] for c in CONFIGS}
    f = OUT / "agraph.log"
    c = None
    for line in (f.read_text(encoding="utf-8").splitlines() if f.exists() else []):
        m = re.match(r"==== \w+ (\w+) rep \d+ \|", line)
        if m:
            c = m.group(1)
            continue
        if c and line.startswith("{") and '"node.end"' in line:
            try:
                e = json.loads(line)
            except json.JSONDecodeError:
                continue
            t[c][0] += e.get("input_tokens", 0)
            t[c][1] += e.get("output_tokens", 0)
    return t


def report(model):
    set_model(model)
    tm = test_measures()
    val = val_rows()
    ids = list(val)
    done = done_of()
    ans = defaultdict(dict)
    for (s, c, r), rec in done.items():
        ans[(s, c)][r] = rec["answers"]
    fails = fails_of()
    used = complete_in(ans, ids, *CONFIGS)
    L = [f"# Single node against graph A on the validation partition. Model {MODEL}\n",
         "Protocol in README.md. Graphs, prompts and code of benchmark 4 (benchmark-4/), unchanged; the calls of the "
         "two configurations alternated. Every measure is computed as in the report of benchmark 4 and in "
         f"benchmark-4/empties.py; beside it, the same measure on the test partition (benchmark 4, {'gemma' if MODEL.startswith('gemma') else 'Haiku'}).\n",
         "Control of the code: on the saved answers of benchmark 4 the same code gives again the 8 rows of graph A of "
         "its report (Holm aside), its rows of empty values and the block single vs rules of empties_out.txt: passed.\n"]
    n_ok = Counter(c for (_, c, _) in done)
    kinds = Counter((r["config"], r["kind"]) for r in fails)
    L += [f"- Runs saved: single {n_ok['single']}/{len(ids) * R}, rules {n_ok['rules']}/{len(ids) * R}. Reports with "
          f"all {R} repetitions valid in both configurations: {len(used)}/{len(ids)}"
          + (f" (missing: {', '.join(s[:8] for s in ids if s not in used)})" if len(used) < len(ids) else "") + ".",
          f"- Failed attempts: " + (", ".join(f"{c} {k} {v}" for (c, k), v in sorted(kinds.items())) or "0") + "."]
    tk = tokens()
    pin, pout = PRICES[MODEL]
    cost = {c: (i * pin + o * pout) / 1e6 for c, (i, o) in tk.items()}
    L.append(f"- Tokens from the log of a-graph"
             + (" (Ollama does not count the input tokens in its cache, so the cost is a lower bound)"
                if MODEL.startswith("gemma") else "") + ": " + "; ".join(f"{c} {i:,} in, {o:,} out, {cost[c]:.2f} $" for c, (i, o) in tk.items())
             + f"; in all {sum(cost.values()):.2f} $.")
    if done:
        starts = [rec["started"] for rec in done.values()]
        gaps = [abs(done[(s, "single", r)]["started"] - done[(s, "rules", r)]["started"])
                for s in ids for r in range(1, R + 1) if (s, "single", r) in done and (s, "rules", r) in done]
        L.append(f"- Time: first run started {time.strftime('%d %b %Y %H:%M', time.localtime(min(starts)))}, last "
                 f"{time.strftime('%H:%M', time.localtime(max(starts)))}. Between the starts of the two runs of a pair "
                 f"(report, repetition): median {median(gaps):.0f} s, mean {sum(gaps) / len(gaps):.0f} s, "
                 f"largest {max(gaps):.0f} s ({len(gaps)} pairs).")
    L.append("")
    if not used:
        L.append("No report with all the repetitions in both configurations: nothing to measure.")
        (OUT / "report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
        print("\n".join(L))
        return
    comps = comparisons(ans, ids)
    holm = run.holm([r[9] for r in comps])
    L += ["## Single node against graph A\n",
          "Difference = single minus graph A: positive when the graph is more stable. Holm over the 8 comparisons of "
          "this table. The test columns are the rows of the report of benchmark 4.\n",
          "| Measure | Reports | single | A | Difference | 95% CI | Reports more / less stable in A | p (signs) | "
          "p (Holm) | Test: single | Test: A | Test: difference [95% CI] |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r, ph, t in zip(comps, holm, tm["comps"]):
        L.append(f"| {r[0]} | {r[1]} | {run.f3(r[2])} | {run.f3(r[3])} | {run.f3(r[4])} | "
                 f"[{run.f3(r[5])}, {run.f3(r[6])}] | {r[7]}/{r[8]} | {r[9]:.3g} | {ph:.3g} | {run.f3(t[2])} | "
                 f"{run.f3(t[3])} | {run.f3(t[4])} [{run.f3(t[5])}, {run.f3(t[6])}] |")
    emp = empties(ans, ids)
    L += ["", "## Empty values\n", "Share of the values left empty, over all the repetitions of the complete reports of "
          "each configuration.\n",
          "| Configuration | Reports | Empty, 26 short fields | Empty, 7 fields of people | Test: 26 short | "
          "Test: people |", "|---|---|---|---|---|---|"]
    for c in CONFIGS:
        n, a, b = emp[c]
        _, ta, tb = tm["emp"][c]
        L.append(f"| {c} | {n} | {a:.1f}% | {b:.1f}% | {ta:.1f}% | {tb:.1f}% |")
    lines, nums, shares, cov = class_lines(ans, ids, classes(val, ids))
    L += ["", "## Covered, missed and unlabelled pairs (benchmark-4/empties.py)\n",
          "Every report × short field: covered when the labelled value is in the lines the agent of graph A receives, "
          "missed when it is labelled and not in them, unlabelled when the report has no labelled value. Share: the "
          "part of the difference of entropy, single minus A, summed over all the pairs, that comes from the class.\n",
          "| Class | Pairs | Empty, single | Empty, A | Entropy, single | Entropy, A | Share | Test: pairs | "
          "Test: empty single / A | Test: entropy single / A | Test: share |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in ("covered", "missed", "unlabelled"):
        n, e1, e2, hs, hg = nums[c]
        tn, te1, te2, ths, thg = tm["nums"][c]
        L.append(f"| {c} | {n} | {e1:.1f}% | {e2:.1f}% | {hs:.3f} | {hg:.3f} | {shares[c]:.1f}% | {tn} | "
                 f"{te1:.1f}% / {te2:.1f}% | {ths:.3f} / {thg:.3f} | {tm['shares'][c]:.1f}% |")
    t = tm["cov"]
    L += ["", f"Covered pairs only, per report: reports {cov[0]}, single {cov[1]:.3f}, A {cov[2]:.3f}, difference "
              f"{cov[3]:.3f} [{cov[4]:.3f}, {cov[5]:.3f}], more / less stable in A {cov[6]}/{cov[7]}, p (signs) "
              f"{cov[8]:.3g}. Test: reports {t[0]}, difference {t[3]:.3f} [{t[4]:.3f}, {t[5]:.3f}], p {t[8]:.3g}.",
          "", "## The question of the review\n"]
    main = comps[0]
    L += [f"- Entropy of the 26 short fields lower in graph A: {'yes' if main[5] > 0 else 'no'} (single {run.f3(main[2])}, "
          f"A {run.f3(main[3])}, difference {run.f3(main[4])}, 95% CI [{run.f3(main[5])}, {run.f3(main[6])}]; test "
          f"{run.f3(tm['comps'][0][4])} [{run.f3(tm['comps'][0][5])}, {run.f3(tm['comps'][0][6])}]).",
          f"- Empty values of the 26 short fields higher in graph A: {'yes' if emp['rules'][1] > emp['single'][1] else 'no'} "
          f"(single {emp['single'][1]:.1f}%, A {emp['rules'][1]:.1f}%; test {tm['emp']['single'][1]:.1f}% and "
          f"{tm['emp']['rules'][1]:.1f}%)."]
    (OUT / "report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


# ---------------------------------------------------------------- main

def lock():
    f = open(HERE / ".lock", "w")
    try:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        sys.exit("another run_val_rules.py is running in this folder")
    return f


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="no model: graphs, utilities, val.csv, order, controls")
    ap.add_argument("--report-only", action="store_true", help="no model: the controls, then report.md")
    ap.add_argument("--model", nargs="+", choices=MODELS, help="only these models (default: gemma, then Haiku)")
    args = ap.parse_args()
    models = [m for m in MODELS if not args.model or m in args.model]
    _lock = lock()
    if args.report_only:
        for m in models:
            if (HERE / "results" / m / "answers.jsonl").exists():
                report(m)
            else:
                print(f"{m}: no answers yet")
        return
    val = val_rows()
    if args.check:
        for m in models:
            set_model(m)
            graphs()
            print(f"{m}: single.yml and rules.yml kept with the run of benchmark 4, equivalent after documented metadata edits to benchmark-4/graphs/; "
                  f"files of the utilities found in the kept folder; a-graph --check ok")
            test_measures()
            print(f"{m}: control of the code on the answers of benchmark 4: passed")
        jobs = order_of(val)
        adjacent = all(jobs[i][0] == jobs[i + 1][0] and jobs[i][2] == jobs[i + 1][2] and jobs[i][1] != jobs[i + 1][1]
                       for i in range(0, len(jobs), 2))
        print(f"val.csv: {len(val)} reports, md5 ok, none in test.csv; runs: {len(jobs)} "
              f"({Counter(j[1] for j in jobs)}), seed {SEED}; the two runs of every pair one after the other: "
              f"{adjacent}; single first in {sum(jobs[i][1] == 'single' for i in range(0, len(jobs), 2))} pairs of "
              f"{len(jobs) // 2}; first six: {[(s[:8], c, r) for s, c, r in jobs[:6]]}; the same order for every model")
        return
    run.signal.signal(run.signal.SIGINT, run.on_interrupt)
    for m in models:
        if not execute(val, m):
            return                     # a stop, a fatal error or an outage: the next model does not start
        report(m)


if __name__ == "__main__":
    main()

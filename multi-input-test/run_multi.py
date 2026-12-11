#!/usr/bin/env python3
"""One agent on every input split gave it: how much of its instability depends on the input.

In benchmark 3 (benchmark-3/) the own instability of an agent is measured on one answer of split only, that of the
lowest repetition (split_fixed). Over the 10 repetitions of the graph, split gives the agent several different texts.
This test runs the agent people (Haiku) 10 times on every different text it received in the 10 repetitions of the
graph of 1 December 2026, with the prompt, schema and settings of split_fixed, and compares, for every report and field:

  current method   the entropy of the 10 answers on the text of the lowest repetition (as split_fixed);
  all inputs       the mean of the entropies on every text, each weighted by how many of the 10 repetitions gave it.

From the same answers: the dependence of the answer on the input, I(Y;X) = H(Y) - sum_x p(x) H(Y|X=x), with H(Y) the
entropy of the mixture of the answers weighted by p(x); the same quantity with the answers shuffled at random among the
texts (groups of the same size), which shows how much the measure finds by chance; the same quantity on "empty or not",
which shows whether the input changes mainly the probability of answering. A positive control (two texts, a node that
gives a fixed and different answer on each: one bit) is in --self-test, which calls no model.

The text the agent receives is what utilities/section.py of the benchmark builds from the answer of split (the section
people, then identity): two repetitions whose sections people and identity are the same give the agent the same text.

    agraph_test /usr/bin/python3 run_multi.py        # Haiku: runs the test, or resumes it; then writes the report
    python3 run_multi.py --model gemma4-31b-cloud    # gemma (no key of Anthropic needed)
    python3 run_multi.py --self-test                 # the controls of the measure, no model called
    python3 run_multi.py --plan                      # the texts and the runs to do, no model called
    python3 run_multi.py --report-only               # only the report of the answers saved so far
    python3 run_multi.py --report-only --report-name report-threshold.md   # the same, in another file
    agraph_test /usr/bin/python3 run_multi.py --random-order --out haiku-5.5-cloud-random --compare haiku-5.5-cloud
                                                     # all the calls shuffled, in a new folder, compared with 5 Dec
    agraph_test /usr/bin/python3 run_multi.py --agent finances --random-order --out haiku-5.5-cloud-finances-random
                                                     # the agent finances (sections finances and identity)

Progress: every 10 seconds the runs done, the failed attempts and the time left. Resume: run the same command again;
the runs done are kept, a last line left incomplete by a stop is taken away first. Ctrl+C once: no new run starts;
twice: the runs in progress are stopped too.

Results in results/<model>/: contexts.json (the texts and their weights), answers.jsonl, fails.csv, observability.log
(the log of a-graph of every run), run.log, kept/ (the files of the run: a resume with any of them changed is
refused), report.md.
"""
import argparse
import csv
import importlib.util
import json
import math
import random
import subprocess
import sys
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import yaml

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BENCH = ROOT / "benchmark-1-2"
V4_RUN = ROOT / "benchmark-3" / "results" / "run_2026-12-01_12-17-56"
V4_NAME = "benchmark_v4"
AGENT = "people"                       # --agent finances changes these two (7 December 2026)
KEYS = ("people", "identity")          # the sections section.py gives the agent in benchmark 3, in this order
AGENTS = ("people", "finances")        # both receive their own section and identity
MODELS = ("haiku-5.5-cloud", "gemma4-31b-cloud")
PERMUTATIONS = 1000
SEED = 0
# precision threshold, fixed on 7 December 2026 (README, "Precision threshold"): the 95% CI of the mean of
# (current method - all inputs) over all reports must lie within [-THRESHOLD, THRESHOLD]
THRESHOLD = 0.022
# --random-order: all the calls of the run shuffled with this seed, so that the 10 calls on one text do not run one
# after the other (added on 7 December 2026, after the second review)
ORDER_SEED = 1


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = load("run", BENCH / "run.py")
run.BASE = HERE                         # graphs, cwd of a-graph and lock in this folder
run.BENCH = {"split": V4_NAME, "split_fixed": V4_NAME}


# ---------------------------------------------------------------- configuration, fields, graph


def load_config():
    cfg = yaml.safe_load((BENCH / "benchmark_config.yml").read_text(encoding="utf-8"))
    cfg["models"] = [m for m in cfg["models"] if m["name"] in MODELS]
    return cfg


def load_fields():
    g = yaml.safe_load((BENCH / "fields.yml").read_text(encoding="utf-8"))["groups"]
    return list(g), [{**f, "group": k} for k, items in g.items() for f in items]


def bench_paths(g):
    for u in g.get("utilities", []):
        u["args"] = ["../benchmark-1-2/" + a if a.startswith("utilities/") else a for a in u["args"]]
    return g


def write_graph(entry, groups, fields):
    """The graph of people alone, built as run_v4.py built it, checked equal to the one run on 1 December 2026 (kept in
    the results of benchmark 3) and with a-graph --check."""
    m = entry["name"]
    g = bench_paths(run.graph_split_fixed(entry, groups, fields, AGENT))
    # kept/ holds the graph as it ran, with the folder names of the work (realkie-containment, benchmark-v4): the same
    # renaming as for publication (check_kept.py) is applied before comparing
    kept = V4_RUN / "kept" / "benchmark-" "v4" / "graphs" / m / f"split_fixed_{AGENT}.yml"
    text = kept.read_text(encoding="utf-8").replace("realkie-" "containment", "benchmark-1-2")
    if yaml.safe_load(text) != g:
        sys.exit(f"the graph of {AGENT} differs from the one of benchmark 3 ({kept.relative_to(ROOT)}): nothing was run")
    p = run.graph_path(m, AGENT)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("# Written by run_multi.py: equal to the graph split_fixed_people of benchmark 3.\n"
                 + yaml.dump(g, Dumper=run._Dumper, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")
    env = {**run.os.environ, "ANTHROPIC_API_KEY": run.os.environ.get("ANTHROPIC_API_KEY") or "placeholder-for-check"}
    r = subprocess.run([run.A_GRAPH, "--check", str(p)], capture_output=True, text=True, cwd=HERE, env=env)
    if r.returncode != 0:
        sys.exit(f"NOT VALID {p.relative_to(HERE)}\n    " + r.stderr.strip().replace("\n", "\n    "))
    return p


# ---------------------------------------------------------------- the texts split gave the agent


def agent_text(split):
    """What utilities/section.py <agent> identity returns: each section with its name, an empty one as (nothing)."""
    parts = []
    for k in KEYS:
        text = split[k].strip() if isinstance(split[k], str) else ""
        parts.append(f"{k.upper()}:\n{text or '(nothing)'}")
    return "\n\n".join(parts)


def section_py(message):
    """The text the real utility gives for a message, to check agent_text."""
    r = subprocess.run(["python3", str(BENCH / "utilities" / "section.py"), *KEYS], input=json.dumps({"text": message}),
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"section.py failed: {r.stderr.strip()}")
    return json.loads(r.stdout)["text"]


def build_contexts(model, R, check=True):
    """For every report with the 10 repetitions of split done on 1 December 2026: the different texts people received,
    in the order of the first repetition that gave each, with the repetitions that gave it, its weight (repetitions /
    R) and the message (the answer of split of its first repetition, as split_fixed sent it). base: the text of the
    repetition split_fixed used (base_rep in processed.csv)."""
    out_dir = V4_RUN / V4_NAME / "output" / model
    processed = run.read_csv(out_dir / "processed.csv")
    ans = run.read_answers(V4_RUN, model, "split", processed)
    base = {}
    for r in processed:
        if r["config"] == "split_fixed" and r["base_rep"]:
            base.setdefault(r["sample"], set()).add(int(r["base_rep"]))
    contexts = {}
    for s in sorted({x for x, _ in ans}):
        reps = {r: ans[(s, r)]["answers"]["split"] for r in range(1, R + 1) if (s, r) in ans}
        if len(reps) != R or s not in base:
            continue
        if len(base[s]) != 1:
            sys.exit(f"{s}: split_fixed used more than one repetition of split {sorted(base[s])}")
        groups = {}
        for r, sp in sorted(reps.items()):
            groups.setdefault(agent_text(sp), []).append(r)
        ctx = []
        for i, (text, rs) in enumerate(groups.items()):
            message = json.dumps(reps[rs[0]], ensure_ascii=False)
            if check and section_py(message) != text:
                sys.exit(f"{s}: the text built here differs from that of section.py")
            ctx.append({"ctx": i, "reps": rs, "weight": len(rs) / R, "message": message})
        b = next(c["ctx"] for c in ctx if next(iter(base[s])) in c["reps"])
        contexts[s] = {"base_rep": next(iter(base[s])), "base_ctx": b, "contexts": ctx}
    return contexts


# ---------------------------------------------------------------- files, resume


def kept_files():
    return [HERE / "run_multi.py", BENCH / "run.py", BENCH / "benchmark_config.yml", BENCH / "fields.yml",
            BENCH / "utilities" / "section.py", *sorted((HERE / "graphs").rglob("*.yml"))]


def keep_or_compare(out):
    kept = out / "kept"
    first = not kept.exists()
    changed = []
    version = subprocess.run([run.A_GRAPH, "--version"], capture_output=True, text=True).stdout.strip()
    for p in kept_files():
        k = kept / p.relative_to(ROOT)
        if first:
            k.parent.mkdir(parents=True, exist_ok=True)
            k.write_bytes(p.read_bytes())
        elif not k.exists() or k.read_bytes() != p.read_bytes():
            changed.append(str(p.relative_to(ROOT)))
    vfile = kept / "a-graph-version.txt"
    if first:
        vfile.write_text(version + "\n", encoding="utf-8")
    elif vfile.read_text(encoding="utf-8").strip() != version:
        changed.append(f"a-graph ({vfile.read_text(encoding='utf-8').strip()} -> {version})")
    if changed:
        sys.exit(f"these files differ from those of the run in progress, kept in {kept}: {changed}. Put them back, or "
                 f"move results/<model>/ away to start a new run.")


def repair(path):
    if not path.exists():
        return 0
    data = path.read_bytes()
    if not data or data.endswith(b"\n"):
        return 0
    keep = data[:data.rfind(b"\n") + 1]
    path.write_bytes(keep)
    return len(data) - len(keep)


FAILS_HEADER = ["sample", "ctx", "rep", "kind", "attempt", "seconds", "reason"]


def read_started(out):
    """(sample, ctx, rep) -> start time of the call, for the answers that have it (runs from 7 December 2026)."""
    f = out / "answers.jsonl"
    started = {}
    for line in (f.read_text(encoding="utf-8").splitlines() if f.exists() else []):
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue
        if "started" in r:
            started[(r["sample"], r["ctx"], r["rep"])] = r["started"]
    return started


def read_done(out):
    """(sample, ctx, rep) -> answer of people, from answers.jsonl (the last line of a key wins)."""
    done = {}
    f = out / "answers.jsonl"
    for line in (f.read_text(encoding="utf-8").splitlines() if f.exists() else []):
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue
        done[(r["sample"], r["ctx"], r["rep"])] = r["answer"]
    return done


def read_tries(out):
    return Counter((r["sample"], int(r["ctx"]), int(r["rep"])) for r in run.read_csv(out / "fails.csv")
                   if r["kind"] == "model")


# ---------------------------------------------------------------- runs


def run_all(cfg, entry, contexts, out, fields, R, log, random_order=False):
    m = entry["name"]
    graph = run.graph_path(m, AGENT)
    per = [f for f in fields if f["group"] == AGENT]
    max_a, timeout = cfg.get("attempts", 3), cfg.get("timeout", 600)
    done, tries = read_done(out), read_tries(out)
    abandoned = {k for k, n in tries.items() if n >= max_a and k not in done}
    order = [(s, c["ctx"], r) for s, v in contexts.items() for c in v["contexts"] for r in range(1, R + 1)]
    if random_order:
        random.Random(ORDER_SEED).shuffle(order)      # the whole list, so a resume keeps the same order
    pos = {job: i for i, job in enumerate(order)}
    jobs = [j for j in order if j not in done and j not in abandoned]
    message = {(s, c["ctx"]): c["message"] for s, v in contexts.items() for c in v["contexts"]}
    total = sum(len(v["contexts"]) for v in contexts.values()) * R
    run.say(f"[{m}] {len(contexts)} reports, {total // R} texts, {total} runs: done {len(done)}, abandoned "
            f"{len(abandoned)}, to do {len(jobs)}", log)
    if not jobs:
        return
    answers = run.Appender(out / "answers.jsonl")
    fails = run.Appender(out / "fails.csv", FAILS_HEADER)
    obs = run.Appender(out / "observability.log")
    lock = threading.Lock()
    outage, in_a_row = [0], [0]

    def one(job):
        recs, n_service = [], 0
        while True:
            if run.STOP.is_set():
                return recs
            started = time.time()
            a, err, alog, secs = run.execute(graph, message[job[:2]], timeout)
            if err is None:
                err = run.check_fields((a or {}).get(AGENT), per)
            if err is None:
                with lock:
                    outage[0] = in_a_row[0] = 0
                recs.append((job, a[AGENT], None, None, 0, alog, secs, started))
                return recs
            kind = run.kind_of(err)
            if kind == "interrupted":
                return recs
            with lock:
                attempt = 0
                if kind == "model":
                    tries[job] += 1
                    attempt = tries[job]
                if kind == "service":
                    n_service += 1
                    outage[0] += 1
                    if outage[0] >= run.SERVICE_OUTAGE:
                        kind = "outage"
                else:
                    outage[0] = 0
                in_a_row[0] = in_a_row[0] + 1 if run.is_400(err) else 0
                if in_a_row[0] >= run.FATAL_400:
                    kind = "fatal"
            recs.append((job, None, err, kind, attempt, alog, secs, started))
            if kind in ("fatal", "outage"):
                run.STOP.set()
                return recs
            if kind == "model" and attempt >= max_a:
                return recs
            if kind == "service":
                if n_service >= run.SERVICE_RETRIES:
                    return recs
                for _ in range(run.SERVICE_PAUSE):
                    if run.STOP.is_set():
                        return recs
                    time.sleep(1)

    t0, last, n, n_fail = time.time(), time.time(), 0, 0
    with ThreadPoolExecutor(cfg.get("parallel", 4)) as ex:
        futures = [ex.submit(one, j) for j in jobs]
        cancelled = False
        for fut in as_completed(futures):
            if run.STOP.is_set() and not cancelled:
                for f in futures:
                    f.cancel()
                cancelled = True
            if fut.cancelled():
                continue
            n += 1
            for (s, c, r), a, err, kind, attempt, alog, secs, started in fut.result():
                obs.line(f"==== {s} ctx {c} rep {r} | {'ERROR ' + err if err else 'ok'} | {secs:.1f}s\n{alog}")
                if err:
                    n_fail += 1
                    fails.row([s, c, r, kind, attempt, f"{secs:.1f}", err])
                    run.say(f"[{m}] ERROR ({kind}) on {s} ctx {c} rep {r}: {err[:200]}", log)
                    if kind == "fatal":
                        run.say(f"[{m}] the configuration is wrong, or the credit is finished: everything stops. "
                                f"Fix it and run again.", log)
                    if kind == "outage":
                        run.say(f"[{m}] {run.SERVICE_OUTAGE} errors of the service in a row: everything stops. "
                                f"Check, then run again.", log)
                else:
                    answers.line(json.dumps({"sample": s, "ctx": c, "rep": r, "seconds": round(secs, 1),
                                             "pos": pos[(s, c, r)], "started": round(started, 1), "answer": a},
                                            ensure_ascii=False))
            if (time.time() - last >= 10 or n == len(jobs)) and not run.STOP.is_set():
                last = time.time()
                el = time.time() - t0
                run.say(f"[{m}] {n}/{len(jobs)}  failed attempts {n_fail}  elapsed {run.duration(el)}  "
                        f"about {run.duration(el / n * (len(jobs) - n))} left", log)
    for a in (answers, fails, obs):
        a.close()


# ---------------------------------------------------------------- measure


def plugin(dist):
    """Entropy in bits of a distribution given as {value: probability}."""
    return -sum(p * math.log2(p) for p in dist.values() if p > 0)


def empirical(values):
    c = Counter(values)
    return {k: n / len(values) for k, n in c.items()}


def decomposition(groups, weights):
    """groups: the answers on every input; weights: p(x). Returns (H(Y), sum_x p(x) H(Y|x), I(Y;X)), plug-in, where
    H(Y) is the entropy of the mixture of the empirical distributions weighted by p(x). I is never negative."""
    mix = Counter()
    for g, w in zip(groups, weights):
        for k, p in empirical(g).items():
            mix[k] += w * p
    h = plugin(mix)
    cond = sum(w * plugin(empirical(g)) for g, w in zip(groups, weights))
    return h, cond, max(0.0, h - cond)


def shuffled_mi(groups, weights, rnd):
    """I(Y;X) with all the answers shuffled at random among the inputs, in groups of the same sizes."""
    pool = [v for g in groups for v in g]
    rnd.shuffle(pool)
    out, i = [], 0
    for g in groups:
        out.append(pool[i:i + len(g)])
        i += len(g)
    return decomposition(out, weights)[2]


def measure_sample(groups_by_field, weights, base, rnd, permutations):
    """Per report, means over the fields of: own instability on the base input and on all inputs (Miller-Madow, as the
    benchmark), received as the current method gives it and I(Y;X) (plug-in), I(Y;X) on empty or not, and the
    distribution of the mean I(Y;X) with the answers shuffled."""
    k = len(weights)
    rows = []
    for groups in groups_by_field:
        h, _, mi = decomposition(groups, weights)
        empty = [["" if v == "" else "x" for v in g] for g in groups]
        mm = [run.entropy(g) for g in groups]
        reference_gap = h - plugin(empirical(groups[base]))
        rows.append({"own_base": mm[base], "own_all": sum(w * e for w, e in zip(weights, mm)),
                     "spread": max(mm) - min(mm), "h": h, "mi": mi,
                     "received_current": max(0.0, reference_gap), "reference_gap": reference_gap,
                     "mi_empty": decomposition(empty, weights)[2],
                     "empty": sum(v == "" for g in groups for v in g) / sum(len(g) for g in groups)})
    res = {key: sum(r[key] for r in rows) / len(rows) for key in rows[0]}
    res["fields"] = rows
    res["k"] = k
    if k > 1 and permutations:
        null = [sum(shuffled_mi(g, weights, rnd) for g in groups_by_field) / len(groups_by_field)
                for _ in range(permutations)]
        res["null_mean"] = sum(null) / len(null)
        res["p"] = (1 + sum(x >= res["mi"] - 1e-12 for x in null)) / (permutations + 1)
    else:
        res["null_mean"], res["p"] = 0.0, float("nan")
    return res


def self_test():
    """The controls of the measure, no model called."""
    rnd = random.Random(SEED)
    lines = []
    # positive control: two equiprobable inputs, a node that gives a fixed and different answer on each
    g = [["A"] * 10, ["B"] * 10]
    h, cond, mi = decomposition(g, [0.5, 0.5])
    null = [shuffled_mi(g, [0.5, 0.5], rnd) for _ in range(PERMUTATIONS)]
    p = (1 + sum(x >= mi - 1e-12 for x in null)) / (PERMUTATIONS + 1)
    lines.append(f"positive control (2 inputs, fixed answer A on one and B on the other): I(Y;X) = {mi:.3f} bits "
                 f"(expected 1), shuffled mean {sum(null) / len(null):.3f}, p {p:.4f}")
    ok = abs(mi - 1) < 1e-9 and p < 0.01
    # weights not equal: 0.7 and 0.3, same node: I = H(0.7, 0.3)
    mi73 = decomposition([["A"] * 10, ["B"] * 10], [0.7, 0.3])[2]
    exp73 = plugin({"a": 0.7, "b": 0.3})
    lines.append(f"weights 0.7 and 0.3, same node: I(Y;X) = {mi73:.3f} bits (expected {exp73:.3f})")
    ok &= abs(mi73 - exp73) < 1e-9
    # input that does not matter: 4 inputs, every answer drawn from the same distribution; repeated 200 times, the
    # share of p < 0.05 must be about 0.05
    small = 0
    for _ in range(200):
        g = [[rnd.choices("ABC", weights=[0.7, 0.2, 0.1])[0] for _ in range(10)] for _ in range(4)]
        mi = decomposition(g, [0.25] * 4)[2]
        null = [shuffled_mi(g, [0.25] * 4, rnd) for _ in range(200)]
        small += (1 + sum(x >= mi - 1e-12 for x in null)) / 201 < 0.05
    lines.append(f"input that does not matter (4 inputs, same distribution, 200 trials): p < 0.05 in {small}/200 "
                 f"(expected about 10)")
    ok &= small <= 25
    # one input only: nothing to measure
    lines.append(f"one input only: I(Y;X) = {decomposition([['A', 'B'] * 5], [1.0])[2]:.3f} (expected 0)")
    return ok, lines


def sign_compare(a, b):
    d = [x - y for x, y in zip(a, b)]
    lo, hi = run.bootstrap(d)
    return run.mean(a), run.mean(b), run.mean(d), lo, hi, sum(v > 1e-12 for v in d), sum(v < -1e-12 for v in d), \
        run.sign_test(d)


def measures(contexts, out, per, R):
    """The measures of every report complete in a results folder; the shuffles start from SEED, so the same answers
    always give the same numbers."""
    done = read_done(out)
    rnd = random.Random(SEED)
    complete = [s for s, v in contexts.items()
                if all((s, c["ctx"], r) in done for c in v["contexts"] for r in range(1, R + 1))]
    res = {}
    for s in complete:
        v = contexts[s]
        weights = [c["weight"] for c in v["contexts"]]
        groups_by_field = [[[run.value(f, done[(s, c["ctx"], r)][f["id"]]) for r in range(1, R + 1)]
                            for c in v["contexts"]] for f in per]
        res[s] = measure_sample(groups_by_field, weights, v["base_ctx"], rnd, PERMUTATIONS)
    return complete, res


def write_report(cfg, model, contexts, out, fields, R, name="report.md", order="", compare=None):
    per = [f for f in fields if f["group"] == AGENT]
    complete, res = measures(contexts, out, per, R)
    many = [s for s in complete if res[s]["k"] > 1]
    ok, controls = self_test()
    L = [f"# One agent on every input split gave it. Agent {AGENT}, model {model}\n",
         f"- Reports with the 10 repetitions of split of 1 December 2026: {len(contexts)}; complete here (10 answers on "
         f"every text): {len(complete)}; with more than one text: {len(many)}. Texts: "
         f"{sum(len(v['contexts']) for v in contexts.values())}.",
         f"- Fields: the {len(per)} of {AGENT}, normalized as in the benchmark; every value is a mean over them.",
         "- Own instability: entropy of the 10 answers on one text, Miller-Madow, as the benchmark. Current method: on "
         "the text of the repetition used by split_fixed. All inputs: mean over the texts weighted by p(x), the share "
         "of the 10 repetitions of the graph that gave the text.",
         "- I(Y;X): H(Y) of the mixture of the answers weighted by p(x), minus the weighted mean of the entropies on "
         "every text, plug-in (no correction). Received by the current method: H(Y) minus the plug-in entropy on the "
         "text of split_fixed. Shuffled: I(Y;X) with the answers of a report shuffled at random among its texts "
         f"(groups of 10), {PERMUTATIONS} times, seed {SEED}; p = share of shuffles with I at least as large as the real one.",
         "- Comparisons: bootstrap 95% interval over the reports, exact sign test over the reports.",
         *([f"- Order of the calls: {order}."] if order else []), "",
         "## Controls of the measure (no model)\n", *[f"- {x}" for x in controls],
         f"- {'all passed' if ok else 'NOT PASSED: the numbers below are not usable'}\n"]
    if not complete:
        (out / name).write_text("\n".join(L) + "\n", encoding="utf-8")
        return

    def row(label, used, a, b):
        ma, mb, md, lo, hi, pos, neg, p = sign_compare([res[s][a] for s in used], [res[s][b] for s in used])
        return f"| {label} | {len(used)} | {run.f3(ma)} | {run.f3(mb)} | {run.f3(md)} | [{run.f3(lo)}, {run.f3(hi)}] | " \
               f"{pos}/{neg} | {p:.3g} |"

    head = "| Measure | Reports | A | B | A minus B | 95% CI | Reports A > B / A < B | p (signs) |\n|---|---|---|---|---|---|---|---|"
    L += ["## Own instability: one input against all inputs\n",
          "A: current method (one text). B: all inputs.\n", head,
          row("all reports", complete, "own_base", "own_all"),
          row("reports with more than one text", many, "own_base", "own_all"), ""]
    lo, hi = sign_compare([res[s]["own_base"] for s in complete], [res[s]["own_all"] for s in complete])[3:5]
    absd = lambda used: run.mean([abs(res[s]["own_base"] - res[s]["own_all"]) for s in used])
    L += [f"Precision threshold (README): the 95% CI of A minus B on all reports must lie within "
          f"[-{THRESHOLD}, {THRESHOLD}] bits. CI [{run.f3(lo)}, {run.f3(hi)}]: "
          f"{'passed' if -THRESHOLD <= lo and hi <= THRESHOLD else 'NOT PASSED'}.\n",
          f"Mean absolute difference per report, |A - B|: {run.f3(absd(complete))} bits on all reports "
          f"({len(complete)}), {run.f3(absd(many))} on the reports with more than one text ({len(many)}).\n",
          "Spread: on the reports with more than one text, mean over the reports of the largest minus the smallest "
          f"own instability among their texts: {run.f3(run.mean([res[s]['spread'] for s in many]))} bits.\n",
          "## Dependence on the input\n",
          "Reports with more than one text. A: I(Y;X), real answers. B: I(Y;X) with the answers shuffled (mean).\n",
          head, row("I(Y;X) real against shuffled", many, "mi", "null_mean"),
          row("received, current method, against I(Y;X)", many, "received_current", "mi")]
    if AGENT == "finances":
        L += [row("H(Y) minus reference entropy (signed), against I(Y;X)", many, "reference_gap", "mi"), "",
              "In the signed row, the difference between the mixture entropy and the reference entropy is computed "
              "without Miller–Madow correction. Negative differences are retained before averaging. "
              "The current-method row sets negative differences to zero before averaging."]
    L += ["",
          f"- Reports whose I(Y;X) is above the shuffles (p < 0.05): "
          f"{sum(res[s]['p'] < 0.05 for s in many)} of {len(many)}.",
          f"- I(Y;X) on empty or not (mean): {run.f3(run.mean([res[s]['mi_empty'] for s in many]))} bits, against "
          f"{run.f3(run.mean([res[s]['mi'] for s in many]))} on the whole answer.",
          f"- Empty values: {100 * run.mean([res[s]['empty'] for s in complete]):.1f}% of the answers.\n",
          "## Per field (reports with more than one text)\n",
          "| Field | own, current | own, all inputs | I(Y;X) | I(Y;X) on empty or not | empty |\n|---|---|---|---|---|---|"]
    for i, f in enumerate(per):
        get = lambda key: run.mean([res[s]["fields"][i][key] for s in many])
        L.append(f"| {f['id']} | {run.f3(get('own_base'))} | {run.f3(get('own_all'))} | {run.f3(get('mi'))} | "
                 f"{run.f3(get('mi_empty'))} | {100 * get('empty'):.1f}% |")
    L += ["", "## Per report\n",
          "Texts: different texts in the 10 repetitions. Weight: p(x) of the text of split_fixed.\n",
          "| Report | Texts | Weight | Own, current | Own, all inputs | Received, current | I(Y;X) | Shuffled | p | "
          "Empty |\n|---|---|---|---|---|---|---|---|---|---|"]
    for s in sorted(complete, key=lambda s: (res[s]["k"], s)):
        r, v = res[s], contexts[s]
        p = "" if math.isnan(r["p"]) else f"{r['p']:.3f}"
        L.append(f"| {s[:8]} | {r['k']} | {v['contexts'][v['base_ctx']]['weight']:.1f} | {run.f3(r['own_base'])} | "
                 f"{run.f3(r['own_all'])} | {run.f3(r['received_current'])} | {run.f3(r['mi'])} | "
                 f"{run.f3(r['null_mean'])} | {p} | "
                 f"{100 * r['empty']:.0f}% |")
    # the same text on two days: the answers here on the text of split_fixed against those of 1 December 2026
    old = run.read_answers(V4_RUN, model, "split_fixed", run.read_csv(V4_RUN / V4_NAME / "output" / model / "processed.csv"))
    both = [s for s in complete if all((s, r) in old for r in range(1, R + 1))]
    if both:
        a = [run.mean([run.entropy([run.value(f, old[(s, r)]["answers"][AGENT][f["id"]]) for r in range(1, R + 1)])
                       for f in per]) for s in both]
        b = [res[s]["own_base"] for s in both]
        ma, mb, md, lo, hi, pos, neg, p = sign_compare(a, b)
        L += ["", "## The text of split_fixed on two days\n",
              f"Own instability on the same text: split_fixed of 1 December 2026 {run.f3(ma)}, this test {run.f3(mb)} "
              f"(difference {run.f3(md)}, 95% CI [{run.f3(lo)}, {run.f3(hi)}], reports {pos}/{neg}, p {p:.3g}; "
              f"{len(both)} reports)."]
    started = read_started(out)
    spans = [max(t) - min(t) for t in ([started.get((s, c["ctx"], r)) for r in range(1, R + 1)]
                                       for s in complete for c in contexts[s]["contexts"]) if None not in t]
    if spans and len(spans) == sum(len(contexts[s]["contexts"]) for s in complete):
        whole = max(started.values()) - min(started.values())
        L += ["", "## When the calls on one text ran\n",
              f"Time between the first and the last of the {R} calls on the same text: mean "
              f"{sum(spans) / len(spans) / 60:.1f} minutes, median {sorted(spans)[len(spans) // 2] / 60:.1f}, "
              f"shortest {min(spans) / 60:.1f}; the whole run {whole / 60:.1f} minutes ({len(spans)} texts)."]
    if compare is not None:
        L += compare_section(contexts, out, compare, per, R, complete, res)
    fails = run.read_csv(out / "fails.csv")
    L += ["", "## Failures\n",
          f"Failed attempts: {sum(r['kind'] == 'model' for r in fails)} (answers not valid), service errors "
          f"{sum(r['kind'] in ('service', 'outage') for r in fails)}; reports not complete: "
          f"{len(contexts) - len(complete)}."]
    (out / name).write_text("\n".join(L) + "\n", encoding="utf-8")


def compare_section(contexts, out, other, per, R, complete, res):
    """This run against an earlier run on the same texts: the same measures, report by report."""
    ofile = other / "contexts.json"
    if not ofile.exists() or json.loads(ofile.read_text(encoding="utf-8")) != contexts:
        return ["", f"## Against {other.name}\n", f"Not compared: the texts of {other.name} are not the same."]
    ocomplete, ores = measures(contexts, other, per, R)
    both = [s for s in complete if s in ores]
    many = [s for s in both if res[s]["k"] > 1]
    L = ["", f"## Against the run in {other.name}\n",
         f"The same texts and weights. A: this run ({out.name}). B: the earlier run ({other.name}). Reports complete in "
         f"both: {len(both)}; with more than one text: {len(many)}.\n",
         "| Measure | Reports | A | B | A minus B | 95% CI | Reports A > B / A < B | p (signs) |\n"
         "|---|---|---|---|---|---|---|---|"]
    for label, key, used in (("own instability, current method", "own_base", both),
                             ("own instability, all inputs", "own_all", both),
                             ("current method minus all inputs", None, both),
                             ("I(Y;X)", "mi", many), ("I(Y;X), answers shuffled", "null_mean", many)):
        if key:
            a, b = [res[s][key] for s in used], [ores[s][key] for s in used]
        else:
            a = [res[s]["own_base"] - res[s]["own_all"] for s in used]
            b = [ores[s]["own_base"] - ores[s]["own_all"] for s in used]
        ma, mb, md, lo, hi, pos, neg, p = sign_compare(a, b)
        L.append(f"| {label} | {len(used)} | {run.f3(ma)} | {run.f3(mb)} | {run.f3(md)} | [{run.f3(lo)}, {run.f3(hi)}] "
                 f"| {pos}/{neg} | {p:.3g} |")
    return L


# ----------------------------------------------------------------


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", choices=MODELS, default=MODELS[0])
    ap.add_argument("--self-test", action="store_true", help="only the controls of the measure")
    ap.add_argument("--plan", action="store_true", help="only the texts and the runs to do")
    ap.add_argument("--report-only", action="store_true", help="only the report of the answers saved so far")
    ap.add_argument("--agent", choices=AGENTS, default=AGENTS[0],
                    help="the agent of benchmark 3 to run on every text split gave it (default people)")
    ap.add_argument("--random-order", action="store_true",
                    help=f"all the calls shuffled (seed {ORDER_SEED}), not the 10 calls of a text one after the other")
    ap.add_argument("--out", help="folder of the results in results/ (default: the name of the model)")
    ap.add_argument("--compare", help="a folder in results/ with an earlier run on the same texts, to compare with")
    ap.add_argument("--report-name", default="report.md",
                    help="file name of the report in results/<model>/, to keep an earlier report (default report.md)")
    args = ap.parse_args()
    global AGENT, KEYS
    AGENT, KEYS = args.agent, (args.agent, "identity")
    if args.self_test:
        ok, lines = self_test()
        print("\n".join(lines) + f"\n{'all passed' if ok else 'NOT PASSED'}")
        sys.exit(0 if ok else 1)
    run.lock_folder()
    cfg = load_config()
    groups, fields = load_fields()
    entry = next(m for m in cfg["models"] if m["name"] == args.model)
    R = cfg["repetitions"]
    out = HERE / "results" / (args.out or (args.model if AGENT == "people" else f"{args.model}-{AGENT}"))
    compare = HERE / "results" / args.compare if args.compare else None
    if compare is not None and not (compare / "answers.jsonl").exists():
        sys.exit(f"no answers in {compare.relative_to(HERE)}")
    cfile = out / "contexts.json"
    ofile = out / "order.txt"
    order = f"shuffled at random, seed {ORDER_SEED}" if args.random_order else \
        "report after report, text after text, the 10 calls of a text one after the other"
    if args.report_only:
        contexts = json.loads(cfile.read_text(encoding="utf-8"))
        saved = ofile.read_text(encoding="utf-8").strip() if ofile.exists() else ""
        write_report(cfg, args.model, contexts, out, fields, R, args.report_name, saved, compare)
        print(f"report in {(out / args.report_name).relative_to(HERE)}")
        return
    contexts = build_contexts(args.model, R)
    n = sum(len(v["contexts"]) for v in contexts.values())
    print(f"{args.model}: {len(contexts)} reports, {n} different texts for {AGENT}, {n * R} runs; reports with one "
          f"text only: {sum(len(v['contexts']) == 1 for v in contexts.values())}", flush=True)
    if args.plan:
        return
    write_graph(entry, groups, fields)
    out.mkdir(parents=True, exist_ok=True)
    if cfile.exists():
        if json.loads(cfile.read_text(encoding="utf-8")) != contexts:
            sys.exit(f"{cfile.relative_to(HERE)} differs from the texts rebuilt now: nothing was run")
    else:
        cfile.write_text(json.dumps(contexts, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if ofile.exists() and ofile.read_text(encoding="utf-8").strip() != order:
        sys.exit(f"{ofile.relative_to(HERE)} says the order of this run is \"{ofile.read_text(encoding='utf-8').strip()}\": "
                 f"resume it with the same options")
    keep_or_compare(out)
    if not ofile.exists():
        ofile.write_text(order + "\n", encoding="utf-8")
    log = run.Appender(out / "run.log")
    for p in (out / "answers.jsonl", out / "fails.csv"):
        cut = repair(p)
        if cut:
            run.say(f"{p.name}: an incomplete last line ({cut} characters) taken away; its run is done again", log)
    run.signal.signal(run.signal.SIGINT, run.on_interrupt)
    run_all(cfg, entry, contexts, out, fields, R, log, args.random_order)
    write_report(cfg, args.model, contexts, out, fields, R, "report.md", order, compare)
    left = sum(1 for s, v in contexts.items() for c in v["contexts"] for r in range(1, R + 1)
               if (s, c["ctx"], r) not in read_done(out))
    if run.STOP.is_set():
        run.say("stopped: run the same command again to resume", log)
    elif left:
        run.say(f"not completed, {left} runs left (some may be abandoned, see fails.csv). Run the same command again "
                f"to retry those not abandoned; the report so far is in {(out / 'report.md').relative_to(HERE)}", log)
    else:
        run.say(f"completed: the report is in {(out / 'report.md').relative_to(HERE)}", log)
    log.close()


if __name__ == "__main__":
    main()

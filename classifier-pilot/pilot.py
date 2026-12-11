"""Pilot: Ollama decision models (nimble, laya) as a line classifier for split.

Every non-empty line of the 5 reports of the split prompt tests (notes section 7) is classified into one of the
five sections of the graph (identity, addresses, people, finances, texts) or "none", through POST /v1/systemone.
Two forms of input: the line alone, and the line with 2 lines above and 2 below, the line marked. 3 repetitions.
Lines are numbered as in split v4 (clean.py, empty lines left out). Labelled lines from data/test.csv.

    python3 pilot.py            run (resumes after any interruption)
    python3 pilot.py --report   measures only, from the saved answers
    python3 pilot.py --fake URL use another server (for the simulation)
    python3 pilot.py --clef     variant: clef:cloud through the local Ollama server, line alone, 3 repetitions,
                                full section descriptions, 3 calls at a time (results-clef/, report-clef.md)
    python3 pilot.py --short    variant: laya, line alone, 1 repetition, one short sentence per section instead of
                                the list of field descriptions (results-short/, report-short.md)

The benchmark folder is only read.
"""
import argparse
import csv
import importlib.util
import json
import signal
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
BENCH = HERE.parent
OUT = HERE / "results"
ANSWERS = OUT / "answers.jsonl"
FAILS = OUT / "fails.csv"
REPORT = HERE / "report.md"

DOCS = ["fec63cd078fc07f0f6dca3874479ea86", "0e1d0f6884f32475be10cb63a27478be", "3e85c3e819e3b61d0ae04873ee99180f",
        "7232233bcc5b15303d6fe00eba0278b4", "5adcca9bdaa59347247cab8146a89b01"]   # split-prompt-test/report_v1.md
MODELS = ["laya", "nimble"]
FORMS = ["line", "window2"]
REPS = 3
K = 2
TRIES = 3
TIMEOUT = 300
GROUPS = ["identity", "addresses", "people", "finances", "texts"]
MARK = ">>> "

_spec = importlib.util.spec_from_file_location("tsl", BENCH / "split-line-test" / "test_split_line.py")
tsl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tsl)
FIELDS = tsl.run.load_fields()[1]
GROUP_OF = {f["id"]: f["group"] for f in FIELDS}


def criteria():
    c = {}
    for g in GROUPS:
        c[g] = "The line holds: " + " ".join(f["description"] for f in FIELDS if f["group"] == g)
    c["none"] = "The line holds none of the information of the other sections."
    return c


CRITERIA = criteria()
SHORT_CRITERIA = {
    "identity": "The name, registration numbers, financial year end or bank of the charity.",
    "addresses": "A street, town or postcode of an address.",
    "people": "Names, roles or dates of trustees, the examiner, donors or employees.",
    "finances": "Amounts of money in the accounts.",
    "texts": "Objectives and activities, accounting basis, events or projects.",
    "none": "None of these.",
}
INSTRUCTIONS = {
    "line": "This is one line of the annual report of a charity. Which section of the information to extract "
            "does this line belong to?",
    "window2": "These are consecutive lines of the annual report of a charity. Which section of the information "
               "to extract does the line marked with >>> belong to?",
}


def load_docs():
    csv.field_size_limit(10 ** 9)
    docs = {}
    with open(BENCH / "benchmark-1-2" / "data" / "test.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            sid = Path(r["document_path"]).stem
            if sid in DOCS:
                docs[sid] = tsl.truth(r["text"], json.loads(r["labels"]), FIELDS)
    assert set(docs) == set(DOCS), "missing reports"
    return docs


def state_of(lines, n, form):
    """n counts from 1, as split v4."""
    if form == "line":
        return lines[n - 1]
    a, b = max(1, n - K), min(len(lines), n + K)
    return "\n".join((MARK if i == n else "") + lines[i - 1] for i in range(a, b + 1))


def call(host, model, state, form):
    body = {"model": model, "state": state,
            "questions": {"section": {"type": "choice", "instructions": INSTRUCTIONS[form], "criteria": CRITERIA}}}
    req = urllib.request.Request(host + "/v1/systemone", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return json.loads(r.read())


# ---------------------------------------------------------------- run

STOP = False
FATAL = []
WRITE = threading.Lock()
WORKERS = 1


def on_int(signum, frame):
    global STOP
    if STOP:
        raise KeyboardInterrupt
    STOP = True
    print("\nCtrl+C: stopping after the calls in progress (again to stop now)", flush=True)


def repair(path):
    """Drop an incomplete last line left by an interruption."""
    if not path.exists():
        return
    raw = path.read_bytes()
    if raw and not raw.endswith(b"\n"):
        path.write_bytes(raw[:raw.rfind(b"\n") + 1])
        print(f"{path.name}: incomplete last line removed")


def done_keys():
    keys = set()
    if ANSWERS.exists():
        for line in open(ANSWERS, encoding="utf-8"):
            r = json.loads(line)
            keys.add((r["model"], r["form"], r["rep"], r["doc"], r["n"]))
    return keys


FATAL_CODES = (401, 402, 403, 404)


def one_call(host, m, rep, form, d, n, state):
    """One line: up to TRIES attempts; returns the saved row, or None. Raises SystemExit on an account error."""
    for attempt in range(1, TRIES + 1):
        s = time.time()
        try:
            resp = call(host, m, state, form)
            ans = resp["answers"]["section"]
            return {"model": m, "form": form, "rep": rep, "doc": d, "n": n, "choice": ans["choice"],
                    "probabilities": ans["probabilities"], "seconds": round(time.time() - s, 4), "response": resp}
        except Exception as e:
            detail = repr(e)
            if isinstance(e, urllib.error.HTTPError):
                try:
                    detail += " " + e.read().decode(errors="replace")
                except Exception:
                    pass
            with WRITE:
                with open(FAILS, "a", newline="", encoding="utf-8") as f:
                    csv.writer(f).writerow([m, form, rep, d, n, attempt, detail[:500]])
            if isinstance(e, urllib.error.HTTPError) and e.code in FATAL_CODES:
                FATAL.append(detail[:500])
                return None
            time.sleep(2 * attempt)
    return None


def run_all(host):
    OUT.mkdir(exist_ok=True)
    repair(ANSWERS)
    docs = load_docs()
    done = done_keys()
    todo = [(m, rep, form, d, n) for m in MODELS for rep in range(1, REPS + 1) for form in FORMS
            for d in DOCS for n in range(1, len(docs[d]["lines"]) + 1)
            if (m, form, rep, d, n) not in done]
    total = len(todo) + len(done)
    print(f"calls: {total}, done {len(done)}, left {len(todo)}, parallel {WORKERS}", flush=True)
    signal.signal(signal.SIGINT, on_int)
    t0 = time.time()
    count = {"done": 0, "failed": 0}
    queue = list(reversed(todo))

    def worker(out):
        while True:
            with WRITE:
                if STOP or FATAL or not queue:
                    return
                m, rep, form, d, n = queue.pop()
            row = one_call(host, m, rep, form, d, n, state_of(docs[d]["lines"], n, form))
            with WRITE:
                if row is not None:
                    out.write(json.dumps(row) + "\n")
                    out.flush()
                else:
                    count["failed"] += 1
                count["done"] += 1
                k = count["done"]
                if k % 50 == 0 or k == len(todo):
                    el = time.time() - t0
                    print(f"{m} rep {rep} {form}: {k}/{len(todo)} left {len(todo) - k}, {el / k:.2f} s/line, "
                          f"ETA {el / k * (len(todo) - k) / 60:.0f} min, lines failed {count['failed']}", flush=True)

    with open(ANSWERS, "a", encoding="utf-8") as out:
        threads = [threading.Thread(target=worker, args=(out,)) for _ in range(WORKERS)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
    if FATAL:
        print("stopped by an account or model error (see fails.csv):", FATAL[0], flush=True)
    else:
        print("stopped; rerun to resume" if STOP else "done", flush=True)


# ---------------------------------------------------------------- measures

def pct(a, b):
    return f"{100 * a / b:.1f}% ({a}/{b})" if b else "n/a"


TOKENS = {}


def report():
    docs = load_docs()
    rows = {}
    secs = {}
    for line in open(ANSWERS, encoding="utf-8"):
        r = json.loads(line)
        rows.setdefault((r["model"], r["form"]), {}).setdefault((r["doc"], r["n"]), {})[r["rep"]] = r
        secs.setdefault((r["model"], r["form"]), []).append(r["seconds"])
        TOKENS[(r["model"], r["form"])] = TOKENS.get((r["model"], r["form"]), 0) \
            + r["response"].get("usage", {}).get("input_tokens", 0)
    out = ["# Pilot: decision models as line classifier", "",
           f"Reports: {', '.join(d[:8] for d in DOCS)}. Lines: {sum(len(docs[d]['lines']) for d in DOCS)}. "
           f"Repetitions: {REPS}.", ""]
    for (m, form), byline in sorted(rows.items()):
        full = {k: v for k, v in byline.items() if len(v) == REPS}
        if not full:
            out += [f"## {m}, {form}", "", f"- Incomplete: {len(byline)} lines started, none with all {REPS} "
                    f"repetitions.", ""]
            continue
        same_choice = sum(len({v[i]["choice"] for i in v}) == 1 for v in full.values())
        same_probs = sum(len({json.dumps(v[i]["probabilities"], sort_keys=True) for i in v}) == 1
                         for v in full.values())
        # labelled lines: a line is right when the chosen section is the group of one of its fields
        lab_ok = lab_all = lab_stable_ok = 0
        for (d, n), v in full.items():
            groups = {GROUP_OF[f] for f in docs[d]["owner"].get(n, ())}
            if not groups:
                continue
            lab_all += 1
            ok = [v[i]["choice"] in groups for i in v]
            lab_ok += sum(ok)
            lab_stable_ok += all(ok)
        # field found: at least one labelled line of the field classified into its group, per doc and rep
        found = total = 0
        for d in DOCS:
            for fid, ns in docs[d]["lab"].items():
                for i in range(1, REPS + 1):
                    ch = [full.get((d, n), {}).get(i, {}).get("choice") for n in ns]
                    if all(c is None for c in ch):
                        continue
                    total += 1
                    found += GROUP_OF[fid] in ch
        passed = {g: 0 for g in GROUPS + ["none"]}
        nall = 0
        for v in full.values():
            for i in v:
                passed[v[i]["choice"]] = passed.get(v[i]["choice"], 0) + 1
                nall += 1
        s = sorted(secs[(m, form)])
        out += [f"## {m}, {form}", "",
                f"- Lines with all {REPS} repetitions: {len(full)}",
                f"- Same section in all repetitions: {pct(same_choice, len(full))}",
                f"- Same probabilities (exact) in all repetitions: {pct(same_probs, len(full))}",
                f"- Labelled lines put in the section of their field (answers): {pct(lab_ok, lab_all * REPS)}",
                f"- Labelled lines put in the right section in all repetitions: {pct(lab_stable_ok, lab_all)}",
                f"- Fields found (a labelled line of the field in its section, per report and repetition): "
                f"{pct(found, total)}",
                "- Share of the lines per section (all answers): "
                + ", ".join(f"{g} {100 * passed.get(g, 0) / nall:.1f}%" for g in GROUPS + ["none"]),
                f"- Seconds per call: median {s[len(s) // 2]:.3f}, p95 {s[int(len(s) * .95)]:.3f}",
                f"- Input tokens: {TOKENS[(m, form)]:,} in all, {TOKENS[(m, form)] / len(secs[(m, form)]):.0f} "
                f"per call", ""]
    REPORT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


def main():
    global OUT, ANSWERS, FAILS, REPORT, MODELS, FORMS, REPS, CRITERIA, WORKERS
    p = argparse.ArgumentParser()
    p.add_argument("--report", action="store_true")
    p.add_argument("--short", action="store_true")
    p.add_argument("--clef", action="store_true")
    p.add_argument("--fake", default="http://localhost:11434")
    a = p.parse_args()
    if a.short:
        OUT = HERE / "results-short"
        ANSWERS, FAILS, REPORT = OUT / "answers.jsonl", OUT / "fails.csv", HERE / "report-short.md"
        MODELS, FORMS, REPS, CRITERIA = ["laya"], ["line"], 1, SHORT_CRITERIA
    if a.clef:
        OUT = HERE / "results-clef"
        ANSWERS, FAILS, REPORT = OUT / "answers.jsonl", OUT / "fails.csv", HERE / "report-clef.md"
        MODELS, FORMS, WORKERS = ["clef:cloud"], ["line"], 3
    if not a.report:
        run_all(a.fake.rstrip("/"))
    if ANSWERS.exists():
        report()


if __name__ == "__main__":
    main()

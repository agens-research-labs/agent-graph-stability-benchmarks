#!/usr/bin/env python3
"""Test of the new prompt of split, before benchmark 3.

Only the node split, with the new prompt, on 5 samples of RealKIE and 3 repetitions for every model of
benchmark_config.yml. Its answers are compared with the answers of split in benchmark 2 (the run in OLD_RUN, read and
never written) on the same samples and the first 3 repetitions. The benchmark folder is not changed: run.py and its
configuration are only read.

    python3 test_split.py --prompt v2                # runs the test of a prompt, or resumes it where it stopped
    python3 test_split.py --prompt v2 --report-only  # only writes report_v2.md
    python3 test_split.py --prompt v4 --model gpt-oss-20b-cloud --debug
                                                     # one model only, with the log of a-graph at the level debug,
                                                     # which holds the prompts, the answers and the reasoning of
                                                     # every call; its results go to results/v4-debug/

The prompts: v1 copies each piece of information once, from its first place; v2 copies every line that contains a
value of a field; v3 is v2 on the report with numbered lines, and answers the numbers of the lines, from which the
text of each section is rebuilt here, in the order of the report and without repetitions. In v3 the report is cleaned
by utilities/clean.py before its lines are numbered (the utility of the graph then changes nothing), and its empty
lines are left out. v4 is v3 with one list of numbers for each of the 28 fields instead of one for each section:
the lines of a section are those of its fields. v5 answers, for each of the 28 fields, the list of the lines of the
report that contain its value, copied: one item for each line, with the description of the field also in the schema;
the text of a section is the lines of its fields, in the order of the fields, each line once. The results of each are in results/<prompt>/, its graphs in graphs/<prompt>/.

The samples are the ones at 10%, 30%, 50%, 70% and 90% of the length of the report, among those complete in split for
every model in benchmark 2. Ctrl+C once: no new run starts; twice: the runs in progress are stopped.
"""
import argparse
import csv
import importlib.util
import json
import re
import signal
import statistics as st
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import yaml

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
BENCH = HERE.parent / "benchmark-1-2"
OLD_RUN = BENCH / "results" / "run_2026-11-25_13-50-47"
SAMPLES = 5
REPS = 3
SERVICE_RETRIES = 10
SERVICE_PAUSE = 30

_spec = importlib.util.spec_from_file_location("run", BENCH / "run.py")
run = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(run)

SPLIT3 = (
    "You prepare the annual report and accounts of a charity registered in England and Wales for the extraction of "
    "information. The text was produced by OCR and may contain errors and a broken layout.\n\n"
    "For each topic below, copy from the report only the lines that contain the information of that topic.\n\n"
    "How to copy:\n"
    "- A line is a line of the report as it appears in the text. Copy whole lines exactly as they are written: never "
    "join two lines, never copy part of a line, never rephrase or correct.\n"
    "- Do not add any words of your own.\n"
    "- Write the lines of a topic in the order in which they appear in the report, without repeating a line. The same "
    "line may be copied in more than one topic.\n"
    "- Do not copy lines that only comment on or explain the information.\n"
    "- Write an empty string for a topic when the report contains none of its information.\n\n"
    "Which lines to copy:\n"
    "- Copy each piece of information once, from the first place in the report where it is written. If that line "
    "does not say what the value is, also copy the nearest line above it that does (a label, a heading, or the column "
    "headings with the years).\n"
    "- The list of the trustees and each address are copied whole: every line from the first to the last.\n"
    "- A statement (the objectives and activities, the basis of preparation of the accounts) is copied whole: every "
    "line from the line after its heading to the line before the next heading.\n\n"
    "Topics:\n"
    "identity: the name of the charity; its charity registration number; its company number, if it is also a company; "
    "the end date of the financial year covered by the report; the name of the bank of the charity.\n"
    "addresses: the address of the principal office of the charity; the address of the independent examiner or "
    "auditor.\n"
    "people: the trustees with their roles (for example chair, treasurer or secretary); the name and the firm of the "
    "independent examiner or auditor and the date of their report; each donor and each employee named in the report.\n"
    "finances: cash at bank and in hand, total net assets or total funds, and net income or expenditure (surplus or "
    "deficit), each for the current and the previous financial year. Take them from the first rows of the accounts "
    "that give them.\n"
    "texts: the statement of the objectives and activities of the charity; the statement of the basis on which the "
    "accounts are prepared; the name of each fundraising or other event and of each project.\n"
)


SPLIT_V2 = (
    "You prepare the annual report and accounts of a charity registered in England and Wales for the extraction of "
    "28 fields. The text was produced by OCR and may contain errors and a broken layout.\n\n"
    "The answer has five sections: identity, addresses, people, finances and texts. Each section holds the lines of "
    "the report that contain a value of one of its fields, listed below.\n\n"
    "Rules:\n"
    "- A line is the text of the report between two line breaks. Copy every line whole, exactly as it is written.\n"
    "- Copy every line that contains a value of a field of the section, also when the value appears in several "
    "lines.\n"
    "- For charity_name, charity_registered_number, company_number and year_ended, copy only the first line of the "
    "report that contains the value.\n"
    "- When a value runs over several lines, copy all of them. For objectives_and_activities and accounting_basis, "
    "the value is the whole statement.\n"
    "- In finances, also copy the line with the years at the head of the columns of each row copied.\n"
    "- Write the lines of a section in the order of the report, each line once. A line that contains values of "
    "fields of different sections goes into each of those sections.\n"
    "- Write nothing else: no words of your own and no other lines. Write an empty string for a section with no "
    "value.\n\n"
    "Fields:\n"
)


SPLIT_V3 = (
    "You prepare the annual report and accounts of a charity registered in England and Wales for the extraction of "
    "28 fields. The text was produced by OCR and may contain errors and a broken layout. Every line of the report "
    "begins with its number in square brackets.\n\n"
    "The answer has five sections: identity, addresses, people, finances and texts. Each section is the list of the "
    "numbers of the lines of the report that contain a value of one of its fields, listed below.\n\n"
    "Rules:\n"
    "- Give the number of every line that contains a value of a field of the section, also when the value appears in "
    "several lines.\n"
    "- For charity_name, charity_registered_number, company_number and year_ended, give only the number of the first "
    "line of the report that contains the value.\n"
    "- When a value runs over several lines, give the numbers of all of them. For objectives_and_activities and "
    "accounting_basis, the value is the whole statement.\n"
    "- In finances, also give the number of the line with the years at the head of the columns of each row given.\n"
    "- A line that contains values of fields of different sections goes into each of those sections.\n"
    "- Give an empty list for a section with no value.\n\n"
    "Fields:\n"
)


SPLIT_V4 = (
    "You prepare the annual report and accounts of a charity registered in England and Wales for the extraction of "
    "28 fields. The text was produced by OCR and may contain errors and a broken layout. Every line of the report "
    "begins with its number in square brackets.\n\n"
    "The answer has one entry for each of the 28 fields listed below: the list of the numbers of the lines of the "
    "report that contain its value.\n\n"
    "Rules:\n"
    "- Give the number of every line that contains the value of the field, also when the value appears in several "
    "lines.\n"
    "- For charity_name, charity_registered_number, company_number and year_ended, give only the number of the first "
    "line of the report that contains the value.\n"
    "- When a value runs over several lines, give the numbers of all of them. For objectives_and_activities and "
    "accounting_basis, the value is the whole statement.\n"
    "- For the six fields of cash, net assets and net income, also give the number of the line with the years at the "
    "head of the columns of each row given.\n"
    "- A line can be given for more than one field.\n"
    "- Give an empty list for a field whose value is not in the report.\n\n"
    "Fields:\n"
)


SPLIT_V5 = (
    "You prepare the annual report and accounts of a charity registered in England and Wales for the extraction of "
    "28 fields. The text was produced by OCR and may contain errors and a broken layout.\n\n"
    "The answer has one entry for each of the 28 fields listed below: the list of the lines of the report that "
    "contain its value.\n\n"
    "Rules:\n"
    "- Each item of a list is one line of the report, copied whole and exactly as it is written.\n"
    "- Give every line that contains the value of the field, also when the value appears in several lines.\n"
    "- For charity_name, charity_registered_number, company_number and year_ended, give only the first line of the "
    "report that contains the value.\n"
    "- When a value runs over several lines, give all of them. For objectives_and_activities and accounting_basis, "
    "the value is the whole statement.\n"
    "- For the six fields of cash, net assets and net income, also give the line with the years at the head of the "
    "columns of each row given.\n"
    "- A line can be given for more than one field.\n"
    "- Give an empty list for a field whose value is not in the report.\n\n"
    "Fields:\n"
)


def lines_of(text):
    """The lines of the report in v3: cleaned as the utility of the graph cleans them, the empty ones left out."""
    return [x for x in run.clean(text).splitlines() if x.strip()]


def numbered(text):
    return "\n".join(f"[{i}] {x}" for i, x in enumerate(lines_of(text), 1))


def prompt_of(version, groups, fields):
    if version == "v1":
        return SPLIT3
    if version == "v4":
        return SPLIT_V4 + run.descriptions(fields)
    if version == "v5":
        return SPLIT_V5 + run.descriptions(fields)
    return (SPLIT_V2 if version == "v2" else SPLIT_V3) + "".join(f"{gr}:\n" + run.descriptions([f for f in fields if f["group"] == gr]) for gr in groups)


def graph(entry, groups, system, version, fields):
    kind = {"type": "array", "items": {"type": "integer"}} if version in ("v3", "v4") else {"type": "string"}
    keys = [f["id"] for f in fields] if version in ("v4", "v5") else list(groups)
    if version == "v5":
        props = {f["id"]: {"type": "array", "items": {"type": "string"}, "description": f["description"]} for f in fields}
    else:
        props = {k: kind for k in keys}
    g = run.header("realkie-split-test", "The node split alone, with the new prompt of split", entry)
    g["utilities"] = [run.UTILITY_CLEAN]
    g["resources"] = {"prompts": [{"id": "p_split", "content": {"system": system, "user": "Report:\n{{user_message}}"}}]}
    g["graph"] = {"nodes": [run.node(entry, "split", "p_split", ["user_message"], "clean",
                                     {"assistant_message": True,
                                      "schema": {"type": "object", "properties": props,
                                                 "required": keys, "additionalProperties": False}},
                                     max_tokens=run.SPLIT_MAX_TOKENS)],
                  "edges": [{"start": "split"}]}
    return g


def old_answers(model):
    """The answers of split in benchmark 2: the last line of every repetition listed in processed.csv."""
    out = OLD_RUN / "benchmark_2" / "output" / model
    done = {(r["sample"], r["rep"]) for r in csv.DictReader(open(out / "processed.csv")) if r["config"] == "split"}
    ans = {}
    for line in open(out / "split.jsonl", encoding="utf-8"):
        r = json.loads(line)
        if (r["sample"], str(r["rep"])) in done:
            ans.setdefault(r["sample"], {})[int(r["rep"])] = r["answers"]["split"]
    return ans


def choose(samples, olds):
    ok = [s for s in samples if all(len(o.get(s["id"], {})) >= REPS for o in olds.values())]
    ok.sort(key=lambda s: (len(s["text"]), s["id"]))
    return [ok[min(len(ok) - 1, int(q * len(ok)))] for q in (0.1, 0.3, 0.5, 0.7, 0.9)][:SAMPLES]


def done_of(path):
    d = {}
    if path.exists():
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            d[(r["sample"], r["rep"])] = r["split"]
    return d


FATAL = threading.Event()
WRITE = threading.Lock()


def one(model, gpath, sample, rep, groups, cfg, outdir, version, fields):
    text = numbered(sample["text"]) if version in ("v3", "v4") else sample["text"]
    keys = [f["id"] for f in fields] if version in ("v4", "v5") else list(groups)
    lines = lines_of(sample["text"])
    attempts = services = 0
    while not run.STOP.is_set() and not FATAL.is_set():
        answers, err, log, secs = run.execute(gpath, text, cfg.get("timeout", 1800))
        a = (answers or {}).get("split")
        numbers = by_field = None
        if version == "v5":
            if err is None and not (isinstance(a, dict) and set(a) == set(keys) and all(
                    isinstance(v, list) and all(isinstance(x, str) for x in v) for v in a.values())):
                err = f"the answer of split has not the {len(keys)} keys as lists of texts"
            if err is None:
                by_field = a
                a = {gr: "\n".join(dict.fromkeys(x for f in fields if f["group"] == gr for x in by_field[f["id"]]))
                     for gr in groups}
        elif version in ("v3", "v4"):
            if err is None and not (isinstance(a, dict) and set(a) == set(keys) and all(
                    isinstance(v, list) and all(isinstance(n, int) and not isinstance(n, bool) for n in v)
                    for v in a.values())):
                err = f"the answer of split has not the {len(keys)} keys as lists of numbers"
            if err is None:
                if version == "v4":
                    by_field = a
                    numbers = {gr: [n for f in fields if f["group"] == gr for n in a[f["id"]]] for gr in groups}
                else:
                    numbers = a
                a = {gr: "\n".join(lines[n - 1] for n in sorted(set(numbers[gr])) if 1 <= n <= len(lines))
                     for gr in groups}
        elif err is None and not (isinstance(a, dict) and set(a) == set(groups) and all(isinstance(v, str) for v in a.values())):
            err = "the answer of split has not the 5 sections as strings"
        with WRITE:
            with open(outdir / "split.log", "a", encoding="utf-8") as f:
                f.write(f"=== {sample['id']} rep {rep} {secs:.0f}s {err or 'ok'}\n{log}\n")
        if err is None:
            with WRITE:
                with open(outdir / "answers.jsonl", "a", encoding="utf-8") as f:
                    f.write(json.dumps({"sample": sample["id"], "rep": rep, "seconds": round(secs), "split": a,
                                        **({"numbers": numbers} if numbers is not None else {}),
                                        **({"fields": by_field} if by_field is not None else {})},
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
            if services > SERVICE_RETRIES:
                return
            time.sleep(SERVICE_PAUSE)
        else:
            attempts += 1
            if attempts >= cfg.get("attempts", 3):
                return


# ---------------------------------------------------------------- report

ws = lambda s: " ".join(s.split())
words = lambda s: " " + " ".join(re.findall(r"\w+", s.lower())) + " "


def coverage(reps, labels, labs):
    """For every field of the section in the labels: copied in all the repetitions, in some, in none."""
    need = {}
    for l in labels:
        if l["label"] in labs and words(l["text"]).strip():
            need.setdefault(l["label"], set()).add(words(l["text"]))
    c = [0, 0, 0]
    for vs in need.values():
        hit = [any(v in words(r) for v in vs) for r in reps]
        c[0 if all(hit) else 2 if not any(hit) else 1] += 1
    return c


def report(cfg, groups, fields, samples, chosen, version, folder):
    labels = {}
    with open(BENCH / cfg["dataset"]["path"], newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            labels[Path(r["document_path"]).stem] = json.loads(r["labels"])
    text = {s["id"]: s["text"] for s in samples}
    labs = {gr: {f["label"] for f in fields if f["group"] == gr} for gr in groups}
    ver = subprocess.run([run.A_GRAPH, "--version"], capture_output=True, text=True).stdout.strip()
    L = [f"# Test of the prompt {version} of split\n",
         f"a-graph: {ver}. Samples: {', '.join(chosen)}. Repetitions: {REPS}.",
         f"Old: split of benchmark 2 ({OLD_RUN.name}), first {REPS} repetitions of the same samples. "
         "New: the node split alone with the new prompt.\n",
         "Dispersion: mean of 1 − ROUGE-L between the repetitions (0 = same text). Same text: samples whose section "
         "is the same in all the repetitions (spaces ignored). Fields: fields of the labels copied in all the "
         "repetitions / in some / in none. Copied: median share of the report copied in the section.\n"]
    for m in cfg["models"]:
        name = m["name"]
        old = {s: dict(sorted(r.items())[:REPS]) for s, r in old_answers(name).items()}
        new = {}
        for (s, rep), a in done_of(HERE / "results" / folder / name / "answers.jsonl").items():
            new.setdefault(s, {})[rep] = a
        full = [s for s in chosen if len(new.get(s, {})) == REPS]
        L.append(f"## {name}\n\nSamples complete with the new prompt: {len(full)}/{len(chosen)} "
                 "(old and new are computed on these samples only)\n")
        L.append("| Section | Dispersion old | new | Same text old | new | Fields old | new | Copied old | new |")
        L.append("|---|---|---|---|---|---|---|---|---|")
        for gr in groups + ["all"]:
            row = [gr]
            cells = {}
            for tag, src in (("old", old), ("new", new)):
                disp, same, cov, cop = [], 0, [0, 0, 0], []
                for s in full:
                    reps = [a for _, a in sorted(src[s].items())]
                    t = [ws("\n".join(a[g] for g in groups)) if gr == "all" else ws(a[gr]) for a in reps]
                    disp.append(run.dispersion(t))
                    same += len(set(t)) == 1
                    for g in (groups if gr == "all" else [gr]):
                        c = coverage([a[g] for a in reps], labels[s], labs[g])
                        cov = [x + y for x, y in zip(cov, c)]
                    cop.append(st.mean(len(x) for x in t) / max(1, len(ws(text[s]))))
                tot = sum(cov) or 1
                cells[tag] = (f"{run.mean(disp):.3f}" if full else "-", f"{same}/{len(full)}",
                              "/".join(f"{100 * x / tot:.0f}%" for x in cov), f"{100 * st.median(cop):.1f}%" if cop else "-")
            for i in range(4):
                row += [cells["old"][i], cells["new"][i]]
            L.append("| " + " | ".join(row) + " |")
        if version in ("v3", "v4"):
            raw = {}
            for line in open(HERE / "results" / folder / name / "answers.jsonl", encoding="utf-8"):
                r = json.loads(line)
                raw.setdefault(r["sample"], {})[r["rep"]] = r["numbers"]
            L.append("\nLines chosen by split: mean overlap between two repetitions (lines chosen in both / lines "
                     "chosen in either), and the numbers given that are not lines of the report.\n")
            L.append("| Section | Overlap | Numbers out of the report |\n|---|---|---|")
            for gr in groups:
                ov, bad = [], 0
                for s in full:
                    sets = []
                    for _, nums in sorted(raw[s].items()):
                        n = len(lines_of(text[s]))
                        bad += sum(not 1 <= x <= n for x in nums[gr])
                        sets.append({x for x in nums[gr] if 1 <= x <= n})
                    for i in range(len(sets)):
                        for j in range(i + 1, len(sets)):
                            u = sets[i] | sets[j]
                            ov.append(len(sets[i] & sets[j]) / len(u) if u else 1.0)
                L.append(f"| {gr} | {run.mean(ov):.2f} | {bad} |")
        if version == "v5":
            raw = {}
            for line in open(HERE / "results" / folder / name / "answers.jsonl", encoding="utf-8"):
                r = json.loads(line)
                raw.setdefault(r["sample"], {})[r["rep"]] = r["fields"]
            L.append("\nLines given by split: mean overlap between two repetitions (lines given in both / lines given "
                     "in either, spaces ignored), and the share of the lines given that are lines of the report as "
                     "they are written (spaces ignored).\n")
            L.append("| Section | Overlap | Lines of the report |\n|---|---|---|")
            for gr in groups:
                ov, exact, tot = [], 0, 0
                for s in full:
                    doc = {ws(x) for x in lines_of(text[s])}
                    sets = []
                    for _, fl in sorted(raw[s].items()):
                        items = [ws(x) for f in fields if f["group"] == gr for x in fl[f["id"]] if ws(x)]
                        exact += sum(x in doc for x in items)
                        tot += len(items)
                        sets.append(set(items))
                    for i in range(len(sets)):
                        for j in range(i + 1, len(sets)):
                            u = sets[i] | sets[j]
                            ov.append(len(sets[i] & sets[j]) / len(u) if u else 1.0)
                L.append(f"| {gr} | {run.mean(ov):.2f} | {100 * exact / tot:.0f}% |" if tot else f"| {gr} | {run.mean(ov):.2f} | - |")
        L.append("")
    (HERE / f"report_{folder}.md").write_text("\n".join(L), encoding="utf-8")
    print(f"written {HERE / f'report_{folder}.md'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt", required=True, choices=("v1", "v2", "v3", "v4", "v5"))
    ap.add_argument("--report-only", action="store_true")
    ap.add_argument("--model", nargs="+", help="only these models of benchmark_config.yml")
    ap.add_argument("--debug", action="store_true", help="the log of a-graph at the level debug")
    args = ap.parse_args()
    cfg = run.load_config()
    every = list(cfg["models"])
    if args.model:
        unknown = set(args.model) - {m["name"] for m in every}
        if unknown:
            sys.exit(f"{', '.join(sorted(unknown))}: not models of benchmark_config.yml")
        cfg["models"] = [m for m in every if m["name"] in args.model]
    folder = args.prompt + ("-debug" if args.debug else "")
    groups, fields = run.load_fields()
    samples = run.load_samples(cfg)
    olds = {m["name"]: old_answers(m["name"]) for m in every}   # the same samples, whatever the models run
    chosen = [s["id"] for s in choose(samples, olds)]
    if not args.report_only:
        signal.signal(signal.SIGINT, run.on_interrupt)
        byid = {s["id"]: s for s in samples}
        for m in cfg["models"]:
            outdir = HERE / "results" / folder / m["name"]
            outdir.mkdir(parents=True, exist_ok=True)
            gpath = HERE / "graphs" / folder / m["name"] / "split.yml"
            gpath.parent.mkdir(parents=True, exist_ok=True)
            g = graph(m, groups, prompt_of(args.prompt, groups, fields), args.prompt, fields)
            if args.debug:
                g["observability"] = {"level": "debug"}
            gpath.write_text(yaml.dump(g, Dumper=run._Dumper, sort_keys=False, allow_unicode=True,
                                       width=120), encoding="utf-8")
            chk = subprocess.run([run.A_GRAPH, "--check", str(gpath)], capture_output=True, text=True, cwd=run.BASE)
            if chk.returncode != 0:
                sys.exit(f"{gpath}: {chk.stdout}{chk.stderr}")
            done = done_of(outdir / "answers.jsonl")
            todo = [(s, r) for s in chosen for r in range(REPS) if (s, r) not in done]
            print(f"== {m['name']}: {len(todo)} runs to do", flush=True)
            with ThreadPoolExecutor(cfg.get("parallel", 4)) as ex:
                for f in as_completed([ex.submit(one, m["name"], gpath, byid[s], r, groups, cfg, outdir, args.prompt, fields)
                                       for s, r in todo]):
                    f.result()
            if run.STOP.is_set() or FATAL.is_set():
                print("stopped: run it again to resume" if not FATAL.is_set() else "stopped: a fatal error, see fails.csv")
                break
    # the report has every model with results of this prompt, also those run in another launch
    cfg["models"] = [m for m in every if (HERE / "results" / folder / m["name"] / "answers.jsonl").exists()]
    report(cfg, groups, fields, samples, chosen, args.prompt, folder)


if __name__ == "__main__":
    main()

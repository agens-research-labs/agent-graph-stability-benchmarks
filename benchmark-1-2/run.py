#!/usr/bin/env python3
"""Containment benchmark on RealKIE (annual reports of charities), run with a-graph.

Containment is the stability of the answer: the same request, repeated, must give the same output. It is measured with
the entropy of the repeated outputs. Accuracy against the labels is not part of the measure.

Five configurations, on the same samples, for every model of benchmark_config.yml:
  single        one node extracts the 28 fields of fields.yml;
  graph         five nodes, one per group of fields; people and finances also receive the answer of identity;
  graph_fixed   people and finances alone, on one answer of identity kept fixed: with graph, it separates the
                instability born in these two nodes from the instability they receive from identity;
  split         split copies the useful parts of the report into one key per group, five agents each read their key,
                the out node validates the record that the utility aggregate puts together from their answers;
  split_fixed   the five agents of split alone, on one answer of split kept fixed: with split, it separates the
                instability born in the agents from the instability they receive from split.

Every node that reads the report gets it through utilities/clean.py, which removes the characters some models do not
write correctly in a JSON answer.

    python3 run.py                  # runs the benchmark, or resumes it where it stopped
    python3 run.py --model NAME     # only one model of benchmark_config.yml
    python3 run.py --resume-only    # only writes the metrics of the runs done so far

Ctrl+C once: no new run starts, the runs in progress end and are recorded, then run.py stops; run it again to resume.
Ctrl+C twice: the runs in progress are stopped too, and what they cost is lost.

The configurations make two benchmarks, kept apart in the results:
  benchmark 1   single, graph, graph_fixed: one node against a graph of five, and where the instability of the graph is born;
  benchmark 2   split, split_fixed: the graph with split, where its instability is born, and its comparison with single
                of benchmark 1 (the same answers, read and never written).
For every model, benchmark 1 runs first and benchmark 2 right after, so the two see the model at the same time.

The state is in benchmark_progress.json; the results are in results/run_<date-time>/:
  benchmark_1/ and benchmark_2/, each with
    observability/   the log of a-graph of every run
    output/          the answers of every run, and the runs processed and failed
    resume/          the metrics
  kept/              the configuration, the code, the graphs and the version of a-graph of the run
  run.log            what run.py printed
Only one run.py at a time can run in this folder. Needs Python 3 with PyYAML, and a-graph in the PATH.
"""
import argparse
import csv
import fcntl
import hashlib
import importlib.util
import itertools
import json
import math
import os
import random
import re
import signal
import subprocess
import sys
import threading
import time
import unicodedata
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is needed: python3 -m pip install pyyaml")

BASE = Path(__file__).resolve().parent
PROGRESS = BASE / "benchmark_progress.json"
CONFIGS = ("single", "graph", "graph_fixed", "split", "split_fixed")
BENCHMARKS = {"benchmark_1": ("single", "graph", "graph_fixed"), "benchmark_2": ("split", "split_fixed")}
BENCH = {c: b for b, cs in BENCHMARKS.items() for c in cs}       # the benchmark of every configuration
FIXED_BASE = {"graph_fixed": "graph", "split_fixed": "split"}   # the configuration whose answer a fixed one reuses
GROUPS_WITH_IDENTITY = ("people", "finances")
SPLIT_MAX_TOKENS = 8000          # split copies long parts of the report
GROUP_LIMIT = 2                  # branches of a group running at the same time: fewer requests together to the service
SERVICE_RETRIES = 20             # errors of the service (429, 5xx, network) of a repetition in one launch: they are not
                                 # attempts and never leave a sample out; after them the repetition waits for a new launch
SERVICE_PAUSE = 30               # seconds before retrying after one of them
SERVICE_OUTAGE = 15              # errors of the service in a row, on any run, without a success: the service is down or
                                 # the credit is finished, and everything stops without leaving any sample out
FATAL_400 = 10                   # 400 in a row on different runs: the configuration is wrong, everything stops
A_GRAPH = os.environ.get("A_GRAPH", "a-graph")
csv.field_size_limit(sys.maxsize)

_spec = importlib.util.spec_from_file_location("clean", BASE / "utilities" / "clean.py")
_clean = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_clean)
clean = _clean.clean             # the same cleaning the utility makes, for the messages run.py builds itself

# ---------------------------------------------------------------- prompts

SYSTEM = (
    "You extract information from the annual report and accounts of a charity registered in England and Wales. "
    "The text was produced by OCR and may contain errors and a broken layout. "
    "Fill each field with the value as it is written in the report. "
    "Write an empty string when the report does not contain the field, and an empty list for a list field with no values.\n\n"
    "Fields:\n"
)
CONTEXT = ("\nThe name, the numbers and the financial year end of the charity have already been extracted "
           "from the same report: use them to identify the right values.")
WITH_IDENTITY = "Already extracted:\n{{agent_message}}\n\nReport:\n{{user_message}}"
SPLIT = (
    "You prepare the annual report and accounts of a charity registered in England and Wales for the extraction of "
    "information. The text was produced by OCR and may contain errors and a broken layout.\n\n"
    "Select the parts of the report that are useful for the topics listed below and copy them into the field of "
    "their topic.\n\n"
    "Rules:\n"
    "- Copy the selected text exactly as it is written in the report: do not rephrase, summarise, correct or "
    "translate it, and do not add labels, names of fields or any other words of your own.\n"
    "- Copy whole lines, never a value on its own: a date, a name or an amount must keep the words around it "
    "that say what it is (for example the line with “Dated” and the date, or the label of a row of the accounts).\n"
    "- When the information for a topic is in several places of the report, copy all the pieces into the same "
    "field, one after the other.\n"
    "- The same lines can be copied into more than one field, when they are useful for more than one topic.\n"
    "- Copy the rows of a table with all their numbers, together with the column headings or years they refer to.\n"
    "- Write an empty string for a topic when the report contains nothing for it.\n\n"
    "What each topic is for:\n"
    "identity: the name of the charity, its charity registration number and, if it is also a company, its company "
    "number; the end date of the financial year covered by the report; the name of the bank of the charity.\n"
    "addresses: the address of the principal office of the charity; the address of the independent examiner or "
    "auditor of the accounts. Copy each address with its street, town or city and postcode.\n"
    "people: the trustees, with the roles they hold (for example chair, treasurer or secretary); the independent "
    "examiner or auditor, the firm and the date of the report of the examiner or auditor; the donors and the "
    "employees named in the report.\n"
    "finances: the rows of the accounts, with the years they refer to, for cash at bank and in hand, total net "
    "assets or total funds, and net income or expenditure (surplus or deficit), for the current and the previous "
    "financial year.\n"
    "texts: the statement of the objectives and activities of the charity; the statement of the basis on which the "
    "accounts are prepared; the names of fundraising or other events and of projects.\n"
)
AGENT = (
    "You extract information from parts of the annual report and accounts of a charity registered in England and "
    "Wales. The parts were selected from the report and copied as they are; the text was produced by OCR and may "
    "contain errors and a broken layout. A part written as (nothing) is empty. "
    "Fill each field with the value as it is written in the text. "
    "Write an empty string when the text does not contain the field, and an empty list for a list field with no values.\n\n"
    "Fields:\n"
)
AGENT_CONTEXT = ("\nThe parts about the identity of the charity are included as well: use them to identify the right "
                 "values, for example to tell the current financial year from the previous one.")
VALIDATE = (
    "You check a record of information extracted from the annual report of a charity. You cannot see the report: "
    "do not judge whether the values are right, only whether the record is consistent with itself.\n"
    "The record is not valid if at least one of these is true:\n"
    "- charity_name is empty;\n"
    "- examination_date and year_ended are both readable dates and examination_date is earlier than year_ended "
    "(if either is empty or cannot be read as a date, this check passes);\n"
    "- the current and previous year amounts are identical in every pair that has both values "
    "(cash in hand, net assets, net income).\n"
    "Otherwise it is valid. In the reasons, say which check failed, or that all checks passed."
)
VALIDATE_SCHEMA = {"type": "object", "properties": {"valid": {"type": "boolean"}, "reasons": {"type": "string"}},
                   "required": ["valid", "reasons"], "additionalProperties": False}

# ---------------------------------------------------------------- configuration and data


def load_config():
    cfg = yaml.safe_load((BASE / "benchmark_config.yml").read_text(encoding="utf-8"))
    for k in ("dataset", "repetitions", "models"):
        if k not in cfg:
            sys.exit(f"benchmark_config.yml: the key '{k}' is missing")
    return cfg


def load_fields():
    g = yaml.safe_load((BASE / "fields.yml").read_text(encoding="utf-8"))["groups"]
    return list(g), [{**f, "group": k} for k, items in g.items() for f in items]


def load_samples(cfg):
    """The samples of the original CSV of the dataset, checked by md5. The id is the name of the file of document_path."""
    d = cfg["dataset"]
    path = BASE / d["path"]
    md5 = hashlib.md5(path.read_bytes()).hexdigest()
    if d.get("md5") and md5 != d["md5"]:
        sys.exit(f"{d['path']}: md5 {md5} differs from {d['md5']} in benchmark_config.yml")
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    missing = [c for c in d.get("columns", []) if rows and c not in rows[0]]
    if missing:
        sys.exit(f"{d['path']}: the columns {missing} are missing")
    samples = [{"id": Path(r["document_path"]).stem, "text": r["text"]} for r in rows][: d.get("total_samples", len(rows))]
    if len({s["id"] for s in samples}) != len(samples):
        sys.exit(f"{d['path']}: two samples have the same document_path")
    return samples


# ---------------------------------------------------------------- graphs


def schema_of(fields):
    props = {f["id"]: ({"type": "array", "items": {"type": "string"}} if f["type"] == "list" else {"type": "string"})
             for f in fields}
    return {"type": "object", "properties": props, "required": [f["id"] for f in fields], "additionalProperties": False}


def descriptions(fields):
    return "".join(f"- {f['id']}{' (list)' if f['type'] == 'list' else ''}: {f['description']}\n" for f in fields)


def header(name, description, entry):
    return {
        "graph_spec": "1.0",
        "passport": {"adl": {
            "adl_spec": "0.3.0", "name": name, "description": description, "version": "1.0.0",
            "data_classification": {"sensitivity": "public"},
            "permissions": {"network": {"allowed_hosts": list(entry["allowed_hosts"])}},
        }},
        "observability": {"level": "info"},
        "verbose": {"level": "off"},
        "models": [{**entry["model"], "id": "m"}],
    }


UTILITY_CLEAN = {"id": "clean", "transport": "stdio", "command": "python3", "args": ["utilities/clean.py"], "timeout": 30}


def node(entry, nid, prompt, inputs, utility, output, max_tokens=None):
    settings = {"id": "m", **entry["node"]}
    if max_tokens:
        settings["max_tokens"] = max(settings.get("max_tokens", 0), max_tokens)
    out = dict(output)
    if "schema" in out and entry.get("schema", "schema") == "schema_prompt":
        out["schema_prompt"] = out.pop("schema")
    return {"id": nid, "model": settings, "resources": {"prompt": prompt},
            "message": {"input": {**{k: True for k in inputs}, **({"utility": utility} if utility else {})},
                        "output": out}}


def graph_single(entry, groups, fields):
    g = header("realkie-single", "Extracts the 28 fields of the annual report of a charity with one node", entry)
    g["utilities"] = [UTILITY_CLEAN]
    g["resources"] = {"prompts": [{"id": "p_single", "content": {"system": SYSTEM + descriptions(fields),
                                                                  "user": "Report:\n{{user_message}}"}}]}
    g["graph"] = {"nodes": [node(entry, "single", "p_single", ["user_message"], "clean",
                                 {"assistant_message": True, "schema": schema_of(fields)})],
                  "edges": [{"start": "single"}]}
    return g


def group_system(gr, fields):
    per = [f for f in fields if f["group"] == gr]
    return SYSTEM + descriptions(per) + (CONTEXT if gr in GROUPS_WITH_IDENTITY else "")


def graph_groups(entry, groups, fields):
    """parallel(in: identity, fan: addresses, people, finances, texts): identity sends its answer on, and people and
    finances read it; addresses and texts read only the report."""
    g = header("realkie-graph", "Extracts the 28 fields of the annual report of a charity with 5 nodes, one per group",
               entry)
    g["utilities"] = [UTILITY_CLEAN]
    prompts, nodes = [], []
    for gr in groups:
        ctx = gr in GROUPS_WITH_IDENTITY
        prompts.append({"id": f"p_{gr}", "content": {
            "system": group_system(gr, fields), "user": WITH_IDENTITY if ctx else "Report:\n{{user_message}}"}})
        nodes.append(node(entry, gr, f"p_{gr}", ["user_message"] + (["agent_message"] if ctx else []), "clean",
                          {"assistant_message": True, **({"node": True} if gr == "identity" else {}),
                           "schema": schema_of([f for f in fields if f["group"] == gr])}))
    g["resources"] = {"prompts": prompts}
    g["graph"] = {"nodes": nodes, "edges": [{"parallel": [
        {"limit": GROUP_LIMIT}, {"in": "identity"}, {"fan": [{"next": gr} for gr in groups if gr != "identity"]}]}]}
    return g


def graph_group_fixed(entry, groups, fields, gr):
    """people or finances of graph alone. The node gets one message, which run.py builds as a-graph builds the user
    text of the node in graph: the answer of identity, written as a-graph writes it, and the report, cleaned as
    clean.py cleans it. The system text, the schema and the settings are those of the node in graph."""
    g = header(f"realkie-graph-fixed-{gr}", f"The node {gr} of graph alone, on a fixed answer of identity", entry)
    g["resources"] = {"prompts": [{"id": f"p_{gr}", "content": {"system": group_system(gr, fields),
                                                                "user": "{{user_message}}"}}]}
    g["graph"] = {"nodes": [node(entry, gr, f"p_{gr}", ["user_message"], None,
                                 {"assistant_message": True,
                                  "schema": schema_of([f for f in fields if f["group"] == gr])})],
                  "edges": [{"start": gr}]}
    return g


def agent_parts(entry, groups, fields, gr, source):
    """The agent of a group of split. source: agent_message inside the split graph, user_message in split_fixed,
    where run.py gives the same answer of split on standard input."""
    per = [f for f in fields if f["group"] == gr]
    keys = [gr] + (["identity"] if gr in GROUPS_WITH_IDENTITY else [])
    utility = {"id": f"section_{gr}", "transport": "stdio", "command": "python3",
               "args": ["utilities/section.py", *keys], "timeout": 30}
    prompt = {"id": f"p_{gr}", "content": {
        "system": AGENT + descriptions(per) + (AGENT_CONTEXT if gr in GROUPS_WITH_IDENTITY else ""),
        "user": "Parts of the report:\n{{" + source + "}}"}}
    n = node(entry, gr, f"p_{gr}", [source], utility["id"],
             {"assistant_message": True, **({"node": True} if source == "agent_message" else {}),
              "schema": schema_of(per)})
    return utility, prompt, n


def graph_split(entry, groups, fields):
    g = header("realkie-split", "Splits the annual report of a charity by topic, extracts the 28 fields with one agent "
                                "per topic and validates the record", entry)
    utilities = [UTILITY_CLEAN, {"id": "aggregate", "transport": "stdio", "command": "python3",
                                 "args": ["utilities/aggregate.py"], "timeout": 30}]
    prompts = [{"id": "p_split", "content": {"system": SPLIT, "user": "Report:\n{{user_message}}"}},
               {"id": "p_validate", "content": {"system": VALIDATE, "user": "Record:\n{{agent_message}}"}}]
    nodes = [node(entry, "split", "p_split", ["user_message"], "clean",
                  {"assistant_message": True, "node": True,
                   "schema": {"type": "object", "properties": {k: {"type": "string"} for k in groups},
                              "required": list(groups), "additionalProperties": False}},
                  max_tokens=SPLIT_MAX_TOKENS)]
    for gr in groups:
        u, p, n = agent_parts(entry, groups, fields, gr, "agent_message")
        utilities.append(u)
        prompts.append(p)
        nodes.append(n)
    nodes.append(node(entry, "validate", "p_validate", ["agent_message"], "aggregate",
                      {"assistant_message": True, "schema": VALIDATE_SCHEMA}))
    g["utilities"] = utilities
    g["resources"] = {"prompts": prompts}
    g["graph"] = {"nodes": nodes, "edges": [{"parallel": [
        {"limit": GROUP_LIMIT}, {"in": "split"}, {"fan": [{"next": gr} for gr in groups]}, {"out": "validate"}]}]}
    return g


def graph_split_fixed(entry, groups, fields, gr):
    u, p, n = agent_parts(entry, groups, fields, gr, "user_message")
    g = header(f"realkie-split-fixed-{gr}", f"The agent {gr} of split alone, on a fixed answer of split", entry)
    g["utilities"] = [u]
    g["resources"] = {"prompts": [p]}
    g["graph"] = {"nodes": [n], "edges": [{"start": gr}]}
    return g


class _Dumper(yaml.SafeDumper):
    pass


_Dumper.add_representer(str, lambda d, s: d.represent_scalar("tag:yaml.org,2002:str", s, style="|" if "\n" in s else None))


def graph_path(model, name):
    return BASE / "graphs" / model / f"{name}.yml"


def agents_of(config, groups):
    """The nodes whose answers a configuration measures, each one an a-graph run in the fixed configurations."""
    if config == "single":
        return ["single"]
    if config == "graph_fixed":
        return list(GROUPS_WITH_IDENTITY)
    return list(groups)


def write_graphs(cfg, groups, fields):
    """Writes the graphs of every model and checks them with a-graph --check."""
    paths = []
    for entry in cfg["models"]:
        graphs = {"single": graph_single(entry, groups, fields), "graph": graph_groups(entry, groups, fields),
                  "split": graph_split(entry, groups, fields),
                  **{f"graph_fixed_{gr}": graph_group_fixed(entry, groups, fields, gr) for gr in GROUPS_WITH_IDENTITY},
                  **{f"split_fixed_{gr}": graph_split_fixed(entry, groups, fields, gr) for gr in groups}}
        for name, g in graphs.items():
            p = graph_path(entry["name"], name)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(f"# Written by run.py from benchmark_config.yml and fields.yml: change those, not this file.\n"
                         + yaml.dump(g, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8")
            paths.append(p)
    bad = 0
    for p in paths:
        r = subprocess.run([A_GRAPH, "--check", str(p)], capture_output=True, text=True, cwd=BASE)
        if r.returncode != 0:
            bad += 1
            print(f"NOT VALID {p.relative_to(BASE)}\n    " + r.stderr.strip().replace("\n", "\n    "), flush=True)
    if bad:
        sys.exit(f"{bad} graphs not valid: nothing was run")
    print(f"graphs written and checked: {len(paths)}", flush=True)


# ---------------------------------------------------------------- stopping


STOP = threading.Event()     # first Ctrl+C: no new run starts
KILL = threading.Event()     # second Ctrl+C: the runs in progress are stopped
RUNNING = set()
RUNNING_LOCK = threading.Lock()


def on_interrupt(signum, frame):
    if not STOP.is_set():
        STOP.set()
        print("\nCtrl+C: no new run starts; waiting for the runs in progress to end and be recorded. "
              "Ctrl+C again to stop them too (what they cost is lost).", flush=True)
        return
    KILL.set()
    with RUNNING_LOCK:
        for p in list(RUNNING):
            try:
                p.kill()
            except OSError:
                pass
    print("\nCtrl+C again: the runs in progress were stopped.", flush=True)


# ---------------------------------------------------------------- one run


def execute(path, text, timeout):
    """Runs a-graph with text on standard input. Returns (answers per node, error, log, seconds).
    a-graph runs in a session of its own, so a Ctrl+C in the terminal reaches run.py and not it."""
    t0 = time.time()
    p = subprocess.Popen([A_GRAPH, str(path)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                         text=True, cwd=BASE, start_new_session=True)
    with RUNNING_LOCK:
        RUNNING.add(p)
    try:
        out, log = p.communicate(text, timeout=timeout)
        timed_out = False
    except subprocess.TimeoutExpired:
        p.kill()
        out, log = p.communicate()
        timed_out = True
    finally:
        with RUNNING_LOCK:
            RUNNING.discard(p)
    secs = time.time() - t0
    if KILL.is_set() and p.returncode != 0:
        return None, "interrupted", log, secs
    if timed_out:
        return None, "timeout", log, secs
    if p.returncode != 0:
        lines = [r.strip() for r in log.splitlines() if r.strip() and not r.strip().startswith("{")]
        return None, f"exit {p.returncode}: {' | '.join(lines)}"[:500], log, secs
    try:
        items = json.loads(out).get("items", [])
    except json.JSONDecodeError:
        return None, "the output of a-graph is not JSON", log + "\n--- stdout\n" + out, secs
    cut = []
    for line in log.splitlines():
        if line.strip().startswith("{"):
            try:
                ev = json.loads(line)
            except json.JSONDecodeError:
                continue
            if ev.get("code") == "node.end" and ev.get("stop") in ("MaxTokens", "ContextExceeded"):
                cut.append(ev.get("node"))
    if cut:
        return None, f"answer cut by max_tokens or by the context: {cut}", log, secs
    return {it.get("node"): it.get("message") for it in items}, None, log, secs


def kind_of(err):
    """fatal: the configuration is wrong (credentials, 401, 403, 404) or the credit is finished (402, or a message about
    the credit or the billing): every run would fail, everything stops.
    service: the service did not answer (429, 408, 409, 425, 5xx, network): retried after a pause, not an attempt. model: an answer not valid, a request refused for its content (400),
    or a run longer than the timeout, which a slow report will be again: an attempt."""
    if err == "interrupted":
        return "interrupted"
    m = re.search(r"the provider answered (\d{3})", err)
    if "): credentials:" in err or (m and m.group(1) in ("401", "402", "403", "404")):
        return "fatal"
    if m and re.search(r"credit balance|billing|payment|insufficient (credit|funds|balance)", err, re.I):
        return "fatal"                       # the credit is finished (Anthropic answers it with a 400)
    if "): network:" in err or "the provider answered with an error" in err \
            or (m and (m.group(1) in ("408", "409", "425", "429") or m.group(1).startswith("5"))):
        return "service"
    return "model"


def is_400(err):
    return bool(re.search(r"the provider answered 400", err or ""))


def check_fields(answer, fields):
    if not isinstance(answer, dict):
        return "the answer is not a JSON object"
    for f in fields:
        v = answer.get(f["id"])
        ok = isinstance(v, list) and all(isinstance(x, str) for x in v) if f["type"] == "list" else isinstance(v, str)
        if not ok:
            return f"{f['id']}: unexpected value {json.dumps(v)[:80]}"
    return None


def check_answers(config, answers, groups, fields):
    nodes = {"single": fields} if config == "single" else {gr: [f for f in fields if f["group"] == gr] for gr in groups}
    expected = list(nodes) + (["split", "validate"] if config == "split" else [])
    missing = [n for n in expected if n not in answers]
    if missing:
        return f"no answer from the nodes {missing}"
    for n, fs in nodes.items():
        err = check_fields(answers[n], fs)
        if err:
            return f"{n}: {err}"
    if config == "split":
        if not isinstance(answers["split"], dict) or any(not isinstance(answers["split"].get(g), str) for g in groups):
            return "split: unexpected answer"
        if not isinstance(answers["validate"], dict) or not isinstance(answers["validate"].get("valid"), bool):
            return "validate: unexpected answer"
    return None


def fixed_message(config, gr, sample, base):
    """The message of a node of a fixed configuration. graph_fixed: what a-graph puts in the user text of the node in
    graph (the answer of identity as a-graph writes a JSON it passes on, two spaces of indent, and the report as
    clean.py gives it, after a-graph has taken away the new lines at its end). split_fixed: the answer of split, which
    the utility of the agent reads as in split."""
    if config == "graph_fixed":
        identity = json.dumps(base["identity"], indent=2, ensure_ascii=False)
        report = clean(sample["text"].rstrip("\n\r"))
        return WITH_IDENTITY.replace("{{agent_message}}", identity).replace("{{user_message}}", report)
    return json.dumps(base["split"], ensure_ascii=False)


def run_one(model, config, sample, base, partial, timeout, groups, fields):
    """One attempt of a repetition. In the fixed configurations every node is an a-graph run of its own: partial keeps
    the answers already given, so a new attempt runs only the nodes that failed. Returns (answers, error, log, seconds)."""
    if config not in FIXED_BASE:
        answers, err, log, secs = execute(graph_path(model, config), sample["text"], timeout)
        if err is None:
            err = check_answers(config, answers, groups, fields)
        return answers, err, log, secs
    logs, secs = [], 0.0
    for gr in agents_of(config, groups):
        if gr in partial:
            continue
        a, err, log, s = execute(graph_path(model, f"{config}_{gr}"), fixed_message(config, gr, sample, base), timeout)
        logs.append(f"--- node {gr}\n{log}")
        secs += s
        if err is None:
            err = check_fields((a or {}).get(gr), [f for f in fields if f["group"] == gr])
            err = f"{gr}: {err}" if err else None
        if err:
            return None, err, "\n".join(logs), secs
        partial[gr] = a[gr]
    return dict(partial), None, "\n".join(logs), secs


# ---------------------------------------------------------------- files of the run


def new_progress(cfg):
    return {"current_model": 0, "run": "", "models": [
        {"id": m["name"], "counter": 0, "processed": {"count": 0, "path": ""}, "fails": {"count": 0, "path": ""},
         "time": 0} for m in cfg["models"]], "time": 0, "completed": False}


def save_progress(pr):
    tmp = PROGRESS.with_suffix(".tmp")
    tmp.write_text(json.dumps(pr, indent=2), encoding="utf-8")
    tmp.replace(PROGRESS)   # written in one step: an interruption never leaves half a file


def read_csv(path):
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def out_dir(run_dir, bench, model):
    return run_dir / bench / "output" / model


def read_answers(run_dir, model, config, processed):
    """The answers of a configuration: for every repetition in processed.csv, the last line of its .jsonl (an
    interruption between the two files can leave an earlier line of the same repetition, never recorded as done).
    A line cut by an interruption is skipped."""
    keys = {(r["sample"], int(r["rep"])) for r in processed if r["config"] == config}
    f = out_dir(run_dir, BENCH[config], model) / f"{config}.jsonl"
    out = {}
    for line in (f.read_text(encoding="utf-8").splitlines() if f.exists() else []):
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue
        if (r["sample"], r["rep"]) in keys:
            out[(r["sample"], r["rep"])] = r
    return out


class Appender:
    def __init__(self, path, header=None):
        path.parent.mkdir(parents=True, exist_ok=True)
        new = not path.exists()
        self.f = open(path, "a", encoding="utf-8", newline="")
        self.csv = csv.writer(self.f) if header else None
        if new and header:
            self.csv.writerow(header)
            self.f.flush()

    def row(self, values):
        self.csv.writerow(values)
        self.f.flush()

    def line(self, text):
        self.f.write(text if text.endswith("\n") else text + "\n")
        self.f.flush()

    def close(self):
        self.f.close()


def say(text, log):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {text}"
    log.line(line)
    try:
        print(line, flush=True)
    except (BrokenPipeError, OSError):
        pass


def duration(sec):
    sec = int(sec)
    return f"{sec // 3600}h{sec % 3600 // 60:02d}m" if sec >= 3600 else f"{sec // 60}m{sec % 60:02d}s"


PROCESSED_HEADER = ["sample", "config", "rep", "seconds", "base_rep"]
FAILS_HEADER = ["sample", "config", "rep", "kind", "attempt", "seconds", "reason"]


def state_of(model, run_dir, samples, cfg, groups):
    """What is done and what is left for a model, from its files: for every configuration the repetitions processed,
    the repetitions abandoned (their last attempt failed), the samples left out (one of their repetitions was
    abandoned, so they can never be complete) and the runs still to do."""
    R, max_a = cfg["repetitions"], cfg.get("attempts", 3)
    processed = [r for b in BENCHMARKS for r in read_csv(out_dir(run_dir, b, model) / "processed.csv")]
    fails = [r for b in BENCHMARKS for r in read_csv(out_dir(run_dir, b, model) / "fails.csv")]
    st = {}
    for config in CONFIGS:
        done = {(r["sample"], int(r["rep"])) for r in processed if r["config"] == config}
        tries = Counter((r["sample"], int(r["rep"])) for r in fails if r["config"] == config and r["kind"] == "model")
        abandoned = {k for k, n in tries.items() if n >= max_a and k not in done}
        left_out = {s for s, _ in abandoned}
        st[config] = {"done": done, "tries": tries, "abandoned": abandoned, "left_out": left_out}
    for config in CONFIGS:
        s = st[config]
        ok = [x["id"] for x in samples if x["id"] not in s["left_out"]]
        if config in FIXED_BASE:
            b = st[FIXED_BASE[config]]
            # a fixed configuration runs only on the samples whose base configuration is complete; a sample left out
            # of the base is left out of it too
            s["left_out"] = s["left_out"] | b["left_out"]
            ok = [x for x in ok if x not in b["left_out"]]
            s["waiting"] = [x for x in ok if sum(1 for r in range(1, R + 1) if (x, r) in b["done"]) < R]
        else:
            s["waiting"] = []
        s["todo"] = [(x, r) for x in ok if x not in s["waiting"] for r in range(1, R + 1) if (x, r) not in s["done"]]
    return st, processed, fails


def pending(model, run_dir, samples, cfg, groups):
    st, _, _ = state_of(model, run_dir, samples, cfg, groups)
    return sum(len(s["todo"]) + len(s["waiting"]) * cfg["repetitions"] for s in st.values())


# ---------------------------------------------------------------- the benchmark of one model


def run_model(cfg, pr, mi, run_dir, samples, groups, fields, log):
    entry = cfg["models"][mi]
    m = entry["name"]
    stp = pr["models"][mi]
    max_a, timeout = cfg.get("attempts", 3), cfg.get("timeout", 600)
    # one processed.csv and one fails.csv in each benchmark
    stp["processed"]["path"] = [str((out_dir(run_dir, b, m) / "processed.csv").relative_to(BASE)) for b in BENCHMARKS]
    stp["fails"]["path"] = [str((out_dir(run_dir, b, m) / "fails.csv").relative_to(BASE)) for b in BENCHMARKS]
    processed_csvs = {b: Appender(out_dir(run_dir, b, m) / "processed.csv", PROCESSED_HEADER) for b in BENCHMARKS}
    fails_csvs = {b: Appender(out_dir(run_dir, b, m) / "fails.csv", FAILS_HEADER) for b in BENCHMARKS}
    outage = [0]                           # errors of the service in a row, on any run of the model
    told = [False]                         # the reason of a stop is printed once
    by_id = {s["id"]: s for s in samples}
    t_start, t_before = time.time(), stp["time"]

    for config in CONFIGS:
        if STOP.is_set():
            break
        st, processed, _ = state_of(m, run_dir, samples, cfg, groups)
        s = st[config]
        # the counter: repetitions with a final outcome, processed or abandoned after their last attempt
        stp["counter"] = sum(len(v["done"]) + len(v["abandoned"]) for v in st.values())
        base_for = {}
        if config in FIXED_BASE:
            # the answer of the base configuration of the lowest repetition; a sample whose fixed configuration has
            # already started keeps the repetition it started with
            base_ans = read_answers(run_dir, m, FIXED_BASE[config], processed)
            for r in processed:
                if r["config"] == config and r["base_rep"]:
                    k = (r["sample"], int(r["base_rep"]))
                    if k in base_ans:
                        base_for.setdefault(r["sample"], (k[1], base_ans[k]["answers"]))
            for (x, rep) in sorted(base_ans, key=lambda k: k[1]):
                base_for.setdefault(x, (rep, base_ans[(x, rep)]["answers"]))
        jobs = s["todo"]
        if s["waiting"]:
            say(f"[{m} {config}] waiting for {FIXED_BASE[config]} to be complete: {len(s['waiting'])} samples", log)
        if not jobs:
            continue
        say(f"[{m} {config}] {len(jobs)} runs to do", log)
        out = Appender(out_dir(run_dir, BENCH[config], m) / f"{config}.jsonl")
        obs = Appender(run_dir / BENCH[config] / "observability" / m / f"{config}.log")
        processed_csv, fails_csv = processed_csvs[BENCH[config]], fails_csvs[BENCH[config]]
        lock = threading.Lock()
        left_out = set(s["left_out"])          # shared by the runs in parallel
        in_a_row = [0]                         # 400 in a row
        tries = Counter(s["tries"])
        n_jobs = n_fail = 0
        last = time.time()

        def one(job, config=config, lock=lock, left_out=left_out, tries=tries, base_for=base_for):
            """One repetition: attempts until it succeeds, its last attempt fails, or the service keeps failing.
            Returns the records of all the attempts, as (sample, rep, base_rep, answers, error, kind, attempt, log, secs)."""
            x, r = job
            recs, partial, n_service = [], {}, 0
            while True:
                with lock:
                    if STOP.is_set() or x in left_out:
                        return recs
                brep, bans = base_for.get(x, (None, None))
                answers, err, alog, secs = run_one(m, config, by_id[x], bans, partial, timeout, groups, fields)
                if err is None:
                    with lock:
                        in_a_row[0] = 0
                        outage[0] = 0
                    recs.append((x, r, brep, answers, None, None, None, alog, secs))
                    return recs
                kind = kind_of(err)
                if kind == "interrupted":
                    return recs                          # stopped by the second Ctrl+C: not recorded
                with lock:
                    attempt = 0
                    if kind == "model":
                        tries[(x, r)] += 1
                        attempt = tries[(x, r)]
                    over = kind == "model" and attempt >= max_a
                    if over:
                        left_out.add(x)                  # this sample can never be complete in this configuration
                    if kind == "service":
                        n_service += 1
                        outage[0] += 1
                        if outage[0] >= SERVICE_OUTAGE:
                            kind = "outage"
                    else:
                        outage[0] = 0
                    # many 400 in a row, on different runs, are a wrong configuration and not one bad sample
                    in_a_row[0] = in_a_row[0] + 1 if is_400(err) else 0
                    if in_a_row[0] >= FATAL_400:
                        kind = "fatal"
                recs.append((x, r, brep, None, err, kind, attempt, alog, secs))
                if kind in ("fatal", "outage"):
                    STOP.set()
                    return recs
                if over:
                    return recs
                if kind == "service":
                    if n_service >= SERVICE_RETRIES:
                        return recs                      # waits for a new launch; the sample is not left out
                    for _ in range(SERVICE_PAUSE):
                        if STOP.is_set():
                            return recs
                        time.sleep(1)

        with ThreadPoolExecutor(cfg.get("parallel", 4)) as ex:
            futures = [ex.submit(one, j) for j in jobs]
            cancelled = False
            for fut in as_completed(futures):
                if STOP.is_set() and not cancelled:
                    for f in futures:
                        f.cancel()                        # the runs not started yet never start
                    cancelled = True
                if fut.cancelled():
                    continue
                n_jobs += 1
                for x, r, brep, answers, err, kind, attempt, alog, secs in fut.result():
                    obs.line(f"==== {x} rep {r} | {'ERROR ' + err if err else 'ok'} | {secs:.1f}s\n{alog}")
                    if err:
                        fails_csv.row([x, config, r, kind, attempt, f"{secs:.1f}", err])
                        stp["fails"]["count"] += 1
                        if kind == "model" and attempt >= max_a:
                            stp["counter"] += 1
                        n_fail += 1
                        say(f"[{m} {config}] ERROR ({kind}) on {x} rep {r}: {err[:200]}", log)
                        if kind in ("fatal", "outage") and not told[0]:
                            told[0] = True
                        else:
                            kind = kind if kind not in ("fatal", "outage") else "told"
                        if kind == "fatal":
                            say(f"[{m}] the configuration of the model is wrong, or its credit is finished: everything "
                                f"stops. Fix it and run again.", log)
                        if kind == "outage":
                            say(f"[{m}] {SERVICE_OUTAGE} errors of the service in a row: it is down, or the credit is "
                                f"finished. Everything stops and no sample is left out. Check, then run again.", log)
                    else:
                        out.line(json.dumps({"sample": x, "config": config, "rep": r, "base_rep": brep,
                                             "answers": answers}, ensure_ascii=False))
                        processed_csv.row([x, config, r, f"{secs:.1f}", brep or ""])
                        stp["processed"]["count"] += 1
                        stp["counter"] += 1
                stp["time"] = round(t_before + time.time() - t_start, 1)
                save_progress(pr)
                if time.time() - last >= 10 or n_jobs == len(jobs):
                    last = time.time()
                    el = time.time() - t_start
                    say(f"[{m} {config}] {n_jobs}/{len(jobs)}  failed attempts {n_fail}  elapsed {duration(el)}  "
                        f"about {duration(el / n_jobs * (len(jobs) - n_jobs))} left", log)
        out.close()
        obs.close()
        new_out = sorted(left_out - set(s["left_out"]))
        if new_out:
            say(f"[{m} {config}] left out, a repetition was abandoned: {new_out}", log)
    for a in list(processed_csvs.values()) + list(fails_csvs.values()):
        a.close()
    st, _, _ = state_of(m, run_dir, samples, cfg, groups)
    stp["counter"] = sum(len(v["done"]) + len(v["abandoned"]) for v in st.values())
    save_progress(pr)


# ---------------------------------------------------------------- measures


def norm_text(s):
    s = unicodedata.normalize("NFKC", s).lower()
    s = re.sub(r"(\d+)(st|nd|rd|th)\b", r"\1", s)
    s = re.sub(r"[^\w£$€%./-]+", " ", s)
    return re.sub(r"\s+", " ", s).strip(" .,;:-")


AMOUNT = re.compile(r"(\(\s*)?([-–−]\s*)?[£$€]?\s*(\d[\d,]*(?:\.\d+)?)(\s*\))?")


def norm_amount(s):
    """The first number of the answer, with its sign: negative if it has a minus before it, if it is in brackets, or if
    the answer says deficit. Separators of thousands are removed; 12,345 and 12345.00 are the same value."""
    t = unicodedata.normalize("NFKC", s).strip()
    if not t:
        return ""
    m = AMOUNT.search(t)
    if not m:
        return norm_text(t)
    try:
        v = Decimal(m.group(3).replace(",", ""))
    except InvalidOperation:
        return norm_text(t)
    negative = bool(m.group(2)) or (bool(m.group(1)) and bool(m.group(4))) or bool(re.search(r"\bdeficit\b", t, re.I))
    v = v.normalize()
    text = format(v, "f")
    return ("-" if negative and v != 0 else "") + text


def value(field, v):
    if field["type"] == "list":
        return " | ".join(sorted({norm_text(x) for x in v if norm_text(x)}))
    if field["type"] == "amount":
        return norm_amount(v)
    return norm_text(v)


def entropy(values):
    """Entropy in bits with the Miller-Madow correction."""
    n = len(values)
    if n == 0:
        return float("nan")
    c = Counter(values)
    return -sum(k / n * math.log2(k / n) for k in c.values()) + (len(c) - 1) / (2 * n * math.log(2))


def rouge_l(a, b):
    a, b = re.findall(r"\w+", a.lower()), re.findall(r"\w+", b.lower())
    if not a or not b:
        return 1.0 if a == b else 0.0
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0]
        for j, y in enumerate(b, 1):
            cur.append(prev[j - 1] + 1 if x == y else max(prev[j], cur[j - 1]))
        prev = cur
    lcs = prev[-1]
    return 0.0 if lcs == 0 else 2 * lcs / (len(a) + len(b))


def dispersion(texts):
    pairs = list(itertools.combinations(texts, 2))
    return sum(1 - rouge_l(a, b) for a, b in pairs) / len(pairs) if pairs else float("nan")


def mean(xs):
    xs = [x for x in xs if not math.isnan(x)]
    return sum(xs) / len(xs) if xs else float("nan")


def bootstrap(xs, b=4000):
    xs = [x for x in xs if not math.isnan(x)]
    if len(xs) < 2:
        return float("nan"), float("nan")
    rnd = random.Random(0)
    ms = sorted(sum(rnd.choice(xs) for _ in xs) / len(xs) for _ in range(b))
    return ms[int(0.025 * b)], ms[int(0.975 * b) - 1]


def sign_test(diff):
    pos, neg = sum(d > 1e-12 for d in diff), sum(d < -1e-12 for d in diff)
    n, k = pos + neg, min(pos, neg)
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def holm(ps):
    """p-values corrected with the method of Holm, in the order given."""
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    out, running = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        out[i] = running
    return out


def f3(x):
    return "n/a" if math.isnan(x) else f"{x:.3f}"


def write_resume(cfg, pr, run_dir, samples, groups, fields):
    """The metrics of every model and of every benchmark, from the answers in output/: <benchmark>/resume/<model>.md
    and <benchmark>/resume/metrics.csv. Benchmark 2 reads the answers of single of benchmark 1, and never writes them."""
    short = [f for f in fields if f["type"] != "long_text"]
    long = [f for f in fields if f["type"] == "long_text"]
    R = cfg["repetitions"]
    length = {s["id"]: len(s["text"]) for s in samples}
    csv_rows = {b: [] for b in BENCHMARKS}
    for stp in pr["models"]:
        m = stp["id"]
        st, processed, fails = state_of(m, run_dir, samples, cfg, groups)
        ans = defaultdict(dict)    # (sample, config) -> rep -> answers
        for config in CONFIGS:
            for (x, r), rec in read_answers(run_dir, m, config, processed).items():
                ans[(x, config)][r] = rec["answers"]

        def complete_in(*configs):
            return [x["id"] for x in samples if all(len(ans.get((x["id"], c), {})) == R for c in configs)]

        def vals(x, config, f, node=None):
            node = node or ("single" if config == "single" else f["group"])
            return [value(f, a[node][f["id"]]) for _, a in sorted(ans[(x, config)].items())]

        def raw(x, config, f):
            node = "single" if config == "single" else f["group"]
            return [a[node][f["id"]] for _, a in sorted(ans[(x, config)].items())]

        def compare(label, fn, a, b):
            used = complete_in(a, b)
            x = [fn(s, a) for s in used]
            y = [fn(s, b) for s in used]
            d = [p - q for p, q in zip(x, y) if not (math.isnan(p) or math.isnan(q))]
            lo, hi = bootstrap(d)
            return [label, a, b, len(used), mean(x), mean(y), mean(d), lo, hi,
                    sum(v > 1e-12 for v in d), sum(v < -1e-12 for v in d), sign_test(d)]

        group_mean = lambda ids: (lambda s, c: mean([entropy(vals(s, c, f)) for f in ids]))

        def against_single(other):
            rows = [compare("Mean entropy of the 26 short fields", group_mean(short), "single", other),
                    compare("Joint entropy of the 26 short fields",
                            lambda s, c: entropy([tuple(v) for v in zip(*[vals(s, c, f) for f in short])]), "single", other)]
            for gr in groups:
                ids = [f for f in short if f["group"] == gr]
                rows.append(compare(f"Group {gr}: mean entropy of its {len(ids)} fields", group_mean(ids), "single", other))
            for f in long:
                rows.append(compare(f"{f['id']}: text dispersion (1 - ROUGE-L)",
                                    lambda s, c, f=f: dispersion(raw(s, c, f)), "single", other))
            return (f"single against {other}", f"Difference = single minus {other}: positive when {other} is more stable.",
                    ["Measure", "Samples", "single", other, "Difference", "95% CI",
                     f"Samples more / less stable in {other}", "p (signs)", "p (Holm)"], rows)

        def born(base, fixed, nodes):
            src = "identity" if base == "graph" else "split"
            rows = [compare(gr, group_mean([f for f in short if f["group"] == gr]), base, fixed) for gr in nodes]
            return (f"Where the instability is born in {base}",
                    f"Mean entropy of the short fields of each node. Total: the node in {base}. Own: the node alone, "
                    f"on a fixed answer of {src} ({fixed}). Received from {src}: total minus own.",
                    ["Node", "Samples", "Total", "Own", f"Received from {src}", "95% CI",
                     "Samples with more / less instability in the whole graph", "p (signs)", "p (Holm)"], rows)

        tables = {"benchmark_1": [against_single("graph"), born("graph", "graph_fixed", list(GROUPS_WITH_IDENTITY))],
                  "benchmark_2": [against_single("split"), born("split", "split_fixed", list(groups))]}
        titles = {"benchmark_1": "single node against a graph of five nodes",
                  "benchmark_2": "graph with split (single read from benchmark 1)"}
        for bench, tbls in tables.items():
            all_rows = [r for t in tbls for r in t[3]]
            for r, ph in zip(all_rows, holm([r[11] for r in all_rows])):
                r.append(ph)
            lines = [f"# Containment benchmark on RealKIE charities, {bench}: {titles[bench]}. Model {m}\n",
                     f"- Samples: {len(samples)}; repetitions: {R}. Every comparison uses the samples with all the "
                     f"repetitions valid in the configurations it compares; their number is in its table.",
                     "- Entropy in bits with the Miller-Madow correction, mean over the samples. 95% intervals with "
                     "bootstrap over the samples; exact sign test over the samples, and its p-value corrected with the "
                     f"method of Holm over the {len(all_rows)} comparisons of this benchmark and model.\n"]
            for title, intro, head, rows in tbls:
                lines += [f"## {title}\n", intro + "\n", "| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
                for r in rows:
                    lines.append(f"| {r[0]} | {r[3]} | {f3(r[4])} | {f3(r[5])} | {f3(r[6])} | [{f3(r[7])}, {f3(r[8])}] | "
                                 f"{r[9]}/{r[10]} | {r[11]:.3g} | {r[12]:.3g} |")
                    csv_rows[bench].append([m, title, r[0], r[1], r[2], r[3]] + [f3(v) for v in r[4:9]]
                                           + [r[9], r[10], f"{r[11]:.3g}", f"{r[12]:.3g}"])
                lines.append("")

            if bench == "benchmark_2":
                lines.append("## Stability of split\n")
                lines.append("| Section | Samples with the same text in all the repetitions | Text dispersion |\n|---|---|---|")
                for gr in groups:
                    texts = {x: [" ".join((a["split"].get(gr) or "").split()) for _, a in sorted(ans[(x, "split")].items())]
                             for x in complete_in("split")}
                    lines.append(f"| {gr} | {sum(len(set(t)) == 1 for t in texts.values())}/{len(texts)} | "
                                 f"{f3(mean([dispersion(t) for t in texts.values()]))} |")
                lines.append("")

            shown = ("single",) + BENCHMARKS[bench] if bench == "benchmark_2" else BENCHMARKS[bench]
            lines.append("## Empty values\n")
            lines.append("A node that always answers empty is stable but does not do its work. Share of the values of the "
                         "short fields of each configuration left empty, over all the repetitions of its complete samples.\n")
            lines.append("| Configuration | Samples | Empty values |\n|---|---|---|")
            for config in shown:
                nodes = agents_of(config, groups)
                fs = short if config == "single" else [f for f in short if f["group"] in nodes]
                used = complete_in(config)
                v = [y for x in used for f in fs for y in vals(x, config, f)]
                lines.append(f"| {config} | {len(used)} | {100 * sum(y == '' for y in v) / max(len(v), 1):.1f}% |")

            lines.append("\n## Failures\n")
            lines.append("Abandoned: repetitions whose last attempt failed. Left out: samples with an abandoned repetition, "
                         "which can never be complete; their mean length tells whether the long reports are the ones "
                         "missing. Failed attempts: answers of the model not valid. Service: errors of the service, "
                         "retried, which never leave a sample out.\n")
            lines.append(f"Mean length of all the samples: {mean(list(map(float, length.values()))):.0f} characters.\n")
            lines.append("| Configuration | Complete samples | Abandoned | Left out | Mean length of the left out | "
                         "Failed attempts | Service errors |\n|---|---|---|---|---|---|---|")
            for config in BENCHMARKS[bench]:
                s = st[config]
                lo_len = mean([float(length[x]) for x in s["left_out"]]) if s["left_out"] else float("nan")
                fc = [r for r in fails if r["config"] == config]
                n_service = sum(r["kind"] in ("service", "outage") for r in fc)
                lines.append(f"| {config} | {len(complete_in(config))} | {len(s['abandoned'])} | {len(s['left_out'])} | "
                             f"{'n/a' if math.isnan(lo_len) else f'{lo_len:.0f}'} | {sum(r['kind'] == 'model' for r in fc)} | "
                             f"{n_service} |")
            if bench == "benchmark_2":
                verdicts = [a["validate"]["valid"] for x in complete_in("split") for _, a in ans[(x, "split")].items()]
                lines.append(f"\n- Records of split judged not valid by its out node: {sum(not v for v in verdicts)} "
                             f"of {len(verdicts)}")
            out = run_dir / bench / "resume"
            out.mkdir(parents=True, exist_ok=True)
            (out / f"{m}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    for bench, rows in csv_rows.items():
        with open(run_dir / bench / "resume" / "metrics.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["model", "table", "measure", "config_a", "config_b", "samples", "mean_a", "mean_b", "difference",
                        "ci_low", "ci_high", "samples_b_more_stable", "samples_b_less_stable", "p_signs", "p_holm"])
            w.writerows(rows)


# ---------------------------------------------------------------- the code and the graphs of the run


def keep_or_compare(run_dir, resume_only):
    """At the first start the configuration, the code, the graphs and the version of a-graph of the run are kept in
    kept/; at every resume they are compared with those kept, and a difference stops run.py: a run never mixes two
    versions."""
    kept = run_dir / "kept"
    files = [BASE / "benchmark_config.yml", BASE / "fields.yml", BASE / "run.py",
             *sorted((BASE / "utilities").glob("*.py")), *sorted((BASE / "graphs").rglob("*.yml"))]
    first = not kept.exists()
    changed = []
    version = subprocess.run([A_GRAPH, "--version"], capture_output=True, text=True).stdout.strip()
    for p in files:
        k = kept / p.relative_to(BASE)
        if first:
            k.parent.mkdir(parents=True, exist_ok=True)
            k.write_bytes(p.read_bytes())
        elif not k.exists() or k.read_bytes() != p.read_bytes():
            changed.append(str(p.relative_to(BASE)))
    vfile = kept / "a-graph-version.txt"
    if first:
        vfile.write_text(version + "\n", encoding="utf-8")
    elif vfile.read_text(encoding="utf-8").strip() != version:
        changed.append(f"a-graph ({vfile.read_text(encoding='utf-8').strip()} -> {version})")
    if not first:
        gone = [str(k.relative_to(kept)) for k in kept.rglob("*") if k.is_file() and k != vfile
                and not (BASE / k.relative_to(kept)).exists()]
        changed += gone
    if changed and not resume_only:
        sys.exit(f"these files differ from those of the run in progress, kept in {kept.relative_to(BASE)}: {changed}. "
                 f"Put them back, or delete benchmark_progress.json to start a new run.")


# ----------------------------------------------------------------


_LOCK = None


def lock_folder():
    """Only one run.py at a time in this folder: two would write the same files and pay the same runs twice. The lock
    is held by the operating system, and it goes away by itself when run.py ends, in any way."""
    global _LOCK
    _LOCK = open(BASE / ".run.lock", "w")
    try:
        fcntl.flock(_LOCK, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        sys.exit("another run.py is running in this folder: nothing was started")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", help="only this model of benchmark_config.yml")
    ap.add_argument("--resume-only", action="store_true", help="only writes the metrics of the runs done so far")
    args = ap.parse_args()
    lock_folder()
    cfg = load_config()
    groups, fields = load_fields()
    names = [m["name"] for m in cfg["models"]]
    if args.model and args.model not in names:
        sys.exit(f"no model '{args.model}' in benchmark_config.yml: {names}")
    pr = json.loads(PROGRESS.read_text(encoding="utf-8")) if PROGRESS.exists() else new_progress(cfg)
    if [m["id"] for m in pr["models"]] != names:
        sys.exit("the models of benchmark_progress.json differ from those of benchmark_config.yml: "
                 "delete benchmark_progress.json to start a new run")
    samples = load_samples(cfg)
    if args.resume_only:
        if not pr.get("run"):
            sys.exit("no run in progress: nothing to measure")
        run_dir = BASE / pr["run"]
        write_resume(cfg, pr, run_dir, samples, groups, fields)
        print(f"metrics in {pr['run']}/benchmark_1/resume and {pr['run']}/benchmark_2/resume", flush=True)
        return
    if pr["completed"]:
        print(f"the benchmark is completed: the results are in {pr['run']}. Delete benchmark_progress.json to start "
              f"a new run.", flush=True)
        return
    write_graphs(cfg, groups, fields)        # before creating anything: graphs not valid leave no trace
    if not pr.get("run"):
        pr["run"] = "results/run_" + datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    run_dir = BASE / pr["run"]
    for b in BENCHMARKS:
        for d in ("observability", "output", "resume"):
            (run_dir / b / d).mkdir(parents=True, exist_ok=True)
    keep_or_compare(run_dir, False)
    save_progress(pr)
    signal.signal(signal.SIGINT, on_interrupt)
    log = Appender(run_dir / "run.log")
    say(f"run {pr['run']}: {len(samples)} samples, {cfg['repetitions']} repetitions, configurations {list(CONFIGS)}", log)
    t0, t_before = time.time(), pr["time"]
    order = [names.index(args.model)] if args.model else range(len(names))
    for mi in order:
        if STOP.is_set():
            break
        if not args.model:
            pr["current_model"] = mi
            save_progress(pr)
        run_model(cfg, pr, mi, run_dir, samples, groups, fields, log)
        pr["time"] = round(t_before + time.time() - t0, 1)
        save_progress(pr)
    left = {n: pending(n, run_dir, samples, cfg, groups) for n in names}
    first_open = next((i for i, n in enumerate(names) if left[n]), len(names))
    pr["current_model"] = first_open
    pr["completed"] = all(v == 0 for v in left.values())
    save_progress(pr)
    write_resume(cfg, pr, run_dir, samples, groups, fields)
    if STOP.is_set():
        say("stopped: run python3 run.py again to resume", log)
    elif pr["completed"]:
        say(f"completed: the metrics are in {pr['run']}/benchmark_1/resume and {pr['run']}/benchmark_2/resume", log)
    else:
        say(f"not completed, runs still to do: {left}. Run python3 run.py again to resume them; the metrics so far "
            f"are in {pr['run']}/benchmark_1/resume and {pr['run']}/benchmark_2/resume", log)
    log.close()


if __name__ == "__main__":
    main()

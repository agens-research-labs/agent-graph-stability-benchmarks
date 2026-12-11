#!/usr/bin/env python3
"""The graph of the keyword rules on RealKIE, for gemma and Haiku: the text of every agent is chosen by code.

Questions:
  1. Is a graph whose agents read lines chosen by code (utilities/rules.py, no model) more stable than the single node
     on the 108 reports?
  2. Is the people group more stable when it is split in three agents, each with the lines of its own fields, than
     with one agent that reads all of them? (The hypothesis: an agent whose text holds more varied topics answers in a
     more dispersed way.)
Stability, not accuracy; the share of empty values is the control measure.

Three configurations, for every model, in this order (the single node first, so that it sees the model at the same
time as the graphs):
  single          the single node of benchmark 1 (benchmark-1-2/run.py, unchanged);
  rules           graph A (sources/rules.yml): identity first, then addresses, people, finances and texts, then
                  validate; every agent reads the lines that the rule of its group chooses; people reads the union of
                  the lines of the rules examiner, trustees and others; people and finances read the lines of the rule
                  identity too, as they read the section identity in benchmark 2. No agent reads the answer of another
                  node: identity runs first only because a group of a-graph starts with one node, and its answer goes
                  only to validate (through a blackboard), which is not measured;
  rules_people3   graph B (sources/rules_people3.yml): the same graph with the people agent split in three agents,
                  examiner, trustees and others, each reading the lines of its own rule.
The rules give the same lines at every repetition, so no agent receives instability from another node: there is no
configuration with a fixed input.

The runs, their attempts, the errors of the service and the measures are those of run.py of the benchmark, imported
read-only: this script only points it to this folder, to these three configurations and to these graphs.
benchmark-1-2/ is never written.

    agraph_test /usr/bin/python3 run_rules.py           # runs the benchmark (gemma, then Haiku), or resumes it
    python3 run_rules.py --model gemma4-31b-cloud       # gemma only (Ollama: no key of Anthropic needed)
    python3 run_rules.py --check                        # only writes the graphs and checks them
    python3 run_rules.py --report-only                  # only writes the report of the runs done so far

Progress: at the start the plan of the runs; while it runs, every 10 seconds a line for the part in progress (runs done
of the part, failed attempts, elapsed time, time left for the part) and every minute a line for the whole benchmark.
Resume: run it again, with the same command. Every finished run is in the files at once, and a run interrupted is done
again; a last line left incomplete by a stop while it was written (power cut, killed process) is taken away first.
Ctrl+C once: no new run starts, the runs in progress end and are recorded; twice: the runs in progress are stopped too.

The state is in progress.json; the results in results/run_<date-time>/:
  rules_graph/output/<model>/          the answers (single.jsonl, rules.jsonl, rules_people3.jsonl), processed.csv,
                                       fails.csv
  rules_graph/observability/<model>/   the log of a-graph of every run
  report/                              <model>.md and metrics.csv
  kept/                                the code, the configuration, the sources, the graphs and the version of a-graph
                                       of the run: a resume with any of them changed is refused
  run.log                              what run_rules.py printed
"""
import argparse
import copy
import csv
import importlib.util
import json
import math
import re
import sys
import threading
import time
from collections import defaultdict
from datetime import datetime
from pathlib import Path

import yaml

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BENCH = ROOT / "benchmark-1-2"
MODELS = ("gemma4-31b-cloud", "haiku-5.5-cloud")
SOURCE_MODEL = "haiku-5.5-cloud"      # the model the sources were written for
BENCH_NAME = "rules_graph"
OVERVIEW_EVERY = 60                   # seconds between two lines on the whole benchmark
GRAPHS = ("rules", "rules_people3")
WITH_IDENTITY = ("people", "examiner", "trustees", "others", "finances")   # agents that read the identity lines too
PEOPLE3 = {"examiner": ["independent_examiner_name", "independent_examiner_company", "examination_date"],
           "trustees": ["trustee_name", "trustee_title"],
           "others": ["named_donor", "named_employee"]}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run = load("run", BENCH / "run.py")

# run.py, pointed to this folder and to the configurations of this benchmark. Its functions read these names when they
# run, so run_model, state_of, read_answers and run_one work here as they work in the benchmark.
run.BASE = HERE
run.PROGRESS = HERE / "progress.json"
run.CONFIGS = ("single",) + GRAPHS
run.BENCHMARKS = {BENCH_NAME: run.CONFIGS}
run.BENCH = {c: BENCH_NAME for c in run.CONFIGS}
run.FIXED_BASE = {}


def nodes_of(config, groups, fields):
    """The nodes of a configuration that answer fields, each with its fields."""
    if config == "single":
        return {"single": fields}
    by_id = {f["id"]: f for f in fields}
    nodes = {}
    for gr in groups:
        if gr == "people" and config == "rules_people3":
            nodes.update({a: [by_id[i] for i in ids] for a, ids in PEOPLE3.items()})
        else:
            nodes[gr] = [f for f in fields if f["group"] == gr]
    return nodes


def node_of(config, f):
    if config == "single":
        return "single"
    if config == "rules_people3" and f["group"] == "people":
        return next(a for a, ids in PEOPLE3.items() if f["id"] in ids)
    return f["group"]


def check_answers(config, answers, groups, fields):
    """run.check_answers, with the nodes of the two graphs: every agent with its fields, and validate."""
    nodes = nodes_of(config, groups, fields)
    expected = list(nodes) + ([] if config == "single" else ["validate"])
    missing = [n for n in expected if n not in answers]
    if missing:
        return f"no answer from the nodes {missing}"
    for n, fs in nodes.items():
        err = run.check_fields(answers[n], fs)
        if err:
            return f"{n}: {err}"
    if config != "single" and (not isinstance(answers["validate"], dict)
                               or not isinstance(answers["validate"].get("valid"), bool)):
        return "validate: unexpected answer"
    return None


_say = run.say


def say(text, log):
    """run.say, without the line of progress of a part after a Ctrl+C: there run.py counts the runs that never started
    as done, and the line would read as the part finished. The line OVERALL at the end gives what was done."""
    if run.STOP.is_set() and re.search(r"\] \d+/\d+  failed attempts", text):
        return
    _say(text, log)


run.check_answers, run.say = check_answers, say


# ---------------------------------------------------------------- configuration, fields


def load_config():
    """benchmark_config.yml of the benchmark, read-only: the same settings, with the models of this benchmark only and
    the path of the CSV relative to this folder."""
    cfg = yaml.safe_load((BENCH / "benchmark_config.yml").read_text(encoding="utf-8"))
    cfg["models"] = [m for m in cfg["models"] if m["name"] in MODELS]
    if [m["name"] for m in cfg["models"]] != list(MODELS):
        sys.exit(f"benchmark_config.yml: the models {list(MODELS)} are not all there")
    cfg["dataset"]["path"] = "../benchmark-1-2/" + cfg["dataset"]["path"]
    return cfg


def load_fields():
    g = yaml.safe_load((BENCH / "fields.yml").read_text(encoding="utf-8"))["groups"]
    return list(g), [{**f, "group": k} for k, items in g.items() for f in items]


# ---------------------------------------------------------------- graphs


def bench_paths(g):
    """The utilities of the benchmark, written in its graphs relative to its folder, relative to this one."""
    for u in g.get("utilities", []):
        u["args"] = ["../benchmark-1-2/" + a if a.startswith("utilities/") else a for a in u["args"]]
    return g


def read_yaml(p):
    return yaml.safe_load(p.read_text(encoding="utf-8"))


def for_model(src, entry):
    """A source, written for Haiku, with the model of entry: its host, its model, the settings of the model on every
    node and the way the schema is enforced, all from benchmark_config.yml, as run.py writes them."""
    g = copy.deepcopy(src)
    g["passport"]["adl"]["permissions"]["network"]["allowed_hosts"] = list(entry["allowed_hosts"])
    g["models"] = [{**entry["model"], "id": "m"}]
    for n in g["graph"]["nodes"]:
        n["model"] = {"id": "m", **entry["node"]}
        out = n["message"]["output"]
        if "schema" in out and entry.get("schema", "schema") == "schema_prompt":
            out["schema_prompt"] = out.pop("schema")
    return g


FIELD_LINE = re.compile(r"^- (\w+)( \(list\))?: (.*)$", re.M)


def checks(sources, groups, fields):
    """The checks that the two sources are what was decided. Returns the differences.
    - every agent answers the fields of its node with the schema of run.py, and its prompt lists them with the
      descriptions of fields.yml, in the same order;
    - the prompt of every agent is that of the agents of benchmark 2 and v4 (run.py: AGENT, the fields, AGENT_CONTEXT
      for the agents that read the identity lines), and the system prompt of validate is VALIDATE of run.py;
    - no agent takes the answer of another node, and every agent reads the lines of its own rule, with those of the
      rule identity for people (or its three agents) and finances, as in benchmark 2;
    - the two graphs are the same but for the people part: the same prompts, nodes, utilities, blackboards, models and
      edges, except that people becomes examiner, trustees and others (same prompt but the list of fields, same input,
      same model, the utility of their rule) and the fan lists the three in its place."""
    diffs = []
    by_id = {f["id"]: f for f in fields}
    for name, g in sources.items():
        prompts = {p["id"]: p["content"] for p in g["resources"]["prompts"]}
        nodes = {n["id"]: n for n in g["graph"]["nodes"]}
        for nid, fs in nodes_of(name, groups, fields).items():
            n = nodes.get(nid)
            if n is None:
                diffs.append(f"{name}: no node {nid}")
                continue
            schema = n["message"]["output"].get("schema")
            if schema != run.schema_of(fs):
                diffs.append(f"{name}: the schema of {nid} is not that of its fields")
            v4 = {"system": run.AGENT + run.descriptions(fs) + (run.AGENT_CONTEXT if nid in WITH_IDENTITY else ""),
                  "user": "Parts of the report:\n{{user_message}}"}
            if prompts[n["resources"]["prompt"]] != v4:
                diffs.append(f"{name}: the prompt of {nid} is not that of the agents of benchmark 2 and v4 (run.py)")
            listed = FIELD_LINE.findall(prompts[n["resources"]["prompt"]]["system"])
            if [(i, d) for i, _, d in listed] != [(f["id"], f["description"]) for f in fs] or \
                    any((lst == " (list)") != (by_id[i]["type"] == "list") for i, lst, _ in listed):
                diffs.append(f"{name}: the prompt of {nid} does not list its fields as fields.yml")
            if n["message"]["input"].get("utility") != ["clean", f"rules_{nid}"]:
                diffs.append(f"{name}: the utilities of {nid} are not clean and rules_{nid}")
            if n["message"]["input"].get("agent_message"):
                diffs.append(f"{name}: {nid} takes the answer of another node: its text would not be chosen by code only")
        utils = {u["id"]: u for u in g["utilities"]}
        for nid in nodes_of(name, groups, fields):
            want = ["utilities/rules.py", nid] + (["identity"] if nid in WITH_IDENTITY else [])
            if utils[f"rules_{nid}"]["args"] != want:
                diffs.append(f"{name}: the rules of {nid} are not {want[1:]}")
        if prompts["p_validate"]["system"] != run.VALIDATE:
            diffs.append(f"{name}: the system prompt of validate is not that of benchmark 2 and v4 (run.py)")
    a, b = sources["rules"], sources["rules_people3"]
    pa = {p["id"]: p["content"] for p in a["resources"]["prompts"]}
    pb = {p["id"]: p["content"] for p in b["resources"]["prompts"]}
    na = {n["id"]: n for n in a["graph"]["nodes"]}
    nb = {n["id"]: n for n in b["graph"]["nodes"]}
    ua = {u["id"]: u for u in a["utilities"]}
    ub = {u["id"]: u for u in b["utilities"]}
    strip = lambda t: re.sub(r"^- \w+( \(list\))?: .*\n", "", t, flags=re.M)    # the lines of the fields, whole
    if set(pa) - {"p_people"} != set(pb) - {f"p_{x}" for x in PEOPLE3} or \
            any(pa[k] != pb[k] for k in pa if k != "p_people"):
        diffs.append("the prompts of the two graphs differ outside the people part")
    for x in PEOPLE3:
        if strip(pb[f"p_{x}"]["system"]) != strip(pa["p_people"]["system"]) or pb[f"p_{x}"]["user"] != pa["p_people"]["user"]:
            diffs.append(f"the prompt of {x} differs from that of people outside the list of fields")
        if nb[x]["model"] != na["people"]["model"] or \
                {k: v for k, v in nb[x]["message"]["input"].items() if k != "utility"} != \
                {k: v for k, v in na["people"]["message"]["input"].items() if k != "utility"}:
            diffs.append(f"the model or the input of {x} differ from those of people")
        if {k: v for k, v in ub[f"rules_{x}"].items() if k not in ("id", "args")} != \
                {k: v for k, v in ua["rules_people"].items() if k not in ("id", "args")} or \
                ub[f"rules_{x}"]["args"] != [x if a == "people" else a for a in ua["rules_people"]["args"]]:
            diffs.append(f"the utility rules_{x} is not rules_people with the rule {x}")
    if set(na) - {"people"} != set(nb) - set(PEOPLE3) or any(na[k] != nb[k] for k in na if k != "people"):
        diffs.append("the nodes of the two graphs differ outside the people part")
    if set(ua) - {"rules_people"} != set(ub) - {f"rules_{x}" for x in PEOPLE3} or \
            any(ua[k] != ub[k] for k in ua if k != "rules_people"):
        diffs.append("the utilities of the two graphs differ outside the people part")
    if a["models"] != b["models"] or a.get("blackboards") != b.get("blackboards"):
        diffs.append("the models or the blackboards of the two graphs differ")
    ea, eb = json.loads(json.dumps(a["graph"]["edges"])), b["graph"]["edges"]
    for item in ea[0]["parallel"]:
        if "fan" in item:
            i = item["fan"].index({"next": "people"})
            item["fan"][i:i + 1] = [{"next": x} for x in PEOPLE3]
    if ea != eb:
        diffs.append("the edges of the two graphs differ outside the people part")
    return diffs


def write_graphs(cfg, groups, fields):
    """Writes the graphs of every model (the single node of the benchmark, the two graphs from their sources), checks
    them against what was decided and with a-graph --check."""
    sources = {name: read_yaml(HERE / "sources" / f"{name}.yml") for name in GRAPHS}
    diffs = checks(sources, groups, fields)
    entries = {m["name"]: m for m in cfg["models"]}
    for name, src in sources.items():
        if for_model(src, entries[SOURCE_MODEL]) != src:
            diffs.append(f"{name}: the source differs from the settings of {SOURCE_MODEL} in benchmark_config.yml")
    paths = []
    for entry in cfg["models"]:
        m = entry["name"]
        graphs = {"single": bench_paths(run.graph_single(entry, groups, fields)),
                  **{name: for_model(src, entry) for name, src in sources.items()}}
        before = bench_paths(read_yaml(BENCH / "graphs" / m / "single.yml"))
        if before != graphs["single"]:
            diffs.append(f"{m}: single differs from the graph of the benchmark")
        for name, g in graphs.items():
            p = run.graph_path(m, name)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("# Written by run_rules.py: change it or the sources, not this file.\n"
                         + yaml.dump(g, Dumper=run._Dumper, sort_keys=False, allow_unicode=True, width=120),
                         encoding="utf-8")
            paths.append(p)
    if diffs:
        sys.exit("the graphs are not what was decided:\n  " + "\n  ".join(diffs))
    # a-graph --check needs the variables of the keys to be set, and calls no model: when the key of Anthropic is not
    # there (gemma alone runs without it), the check gets a placeholder
    env = {**run.os.environ, "ANTHROPIC_API_KEY": run.os.environ.get("ANTHROPIC_API_KEY") or "placeholder-for-check"}
    bad = 0
    for p in paths:
        r = run.subprocess.run([run.A_GRAPH, "--check", str(p)], capture_output=True, text=True, cwd=HERE, env=env)
        if r.returncode != 0:
            bad += 1
            print(f"NOT VALID {p.relative_to(HERE)}\n    " + r.stderr.strip().replace("\n", "\n    "), flush=True)
    if bad:
        sys.exit(f"{bad} graphs not valid: nothing was run")
    print(f"graphs written and checked: {len(paths)} (single as in the benchmark, A and B the same but for people)",
          flush=True)


# ---------------------------------------------------------------- kept files, repair, progress


def kept_files():
    return [HERE / "run_rules.py", *sorted((HERE / "utilities").glob("*.py")), *sorted((HERE / "sources").glob("*.yml")),
            *sorted((HERE / "graphs").rglob("*.yml")),
            BENCH / "run.py", BENCH / "benchmark_config.yml", BENCH / "fields.yml", *sorted((BENCH / "utilities").glob("*.py"))]


def keep_or_compare(run_dir):
    """At the first start the files of the run are kept in kept/ (paths relative to the parent folder); at every resume
    they are compared with those kept, and a difference stops the script: a run never mixes two versions."""
    kept = run_dir / "kept"
    first = not kept.exists()
    changed = []
    version = run.subprocess.run([run.A_GRAPH, "--version"], capture_output=True, text=True).stdout.strip()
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
        sys.exit(f"these files differ from those of the run in progress, kept in {kept.relative_to(HERE)}: {changed}. "
                 f"Put them back, or delete progress.json to start a new run.")


def repair(path):
    """Takes away a last line left incomplete by a stop while it was written, so that the file can be read and the run
    is done again. Returns the number of characters taken away."""
    if not path.exists():
        return 0
    data = path.read_bytes()
    if not data or data.endswith(b"\n"):
        return 0
    keep = data[:data.rfind(b"\n") + 1]
    path.write_bytes(keep)
    return len(data) - len(keep)


PART = {"single": "the single node (1 a-graph run per repetition)",
        "rules": "graph A: identity, 4 agents and validate in 1 a-graph run per repetition",
        "rules_people3": "graph B: identity, 6 agents and validate in 1 a-graph run per repetition"}


def overview(cfg, run_dir, samples, groups, names):
    """One line on the whole benchmark, from the files: for every model and configuration the repetitions done of all."""
    parts, done, total = [], 0, 0
    each = len(samples) * cfg["repetitions"]
    for m in names:
        st, _, _ = run.state_of(m, run_dir, samples, cfg, groups)
        cells = []
        for c in run.CONFIGS:
            d = len(st[c]["done"])
            done += d
            total += each
            cells.append(f"{c} {d}/{each}")
        parts.append(f"{m.split('-')[0]}: " + ", ".join(cells))
    return done, total, " | ".join(parts)


def watcher(cfg, run_dir, samples, groups, names, log, stop, t0):
    while not stop.wait(OVERVIEW_EVERY):
        try:
            done, total, text = overview(cfg, run_dir, samples, groups, names)
        except (ValueError, KeyError, TypeError):
            continue                    # a line of a file being written: the next minute reads it whole
        run.say(f"OVERALL {done}/{total} repetitions ({100 * done / total:.1f}%), elapsed {run.duration(time.time() - t0)}"
                f" | {text}", log)


# ---------------------------------------------------------------- report


def write_report(cfg, pr, run_dir, samples, groups, fields):
    """The metrics of every model, from the answers in output/, with the measures of run.py. report/<model>.md and
    report/metrics.csv.
    Table 1, single against each graph: mean entropy of the 26 short fields, of the short fields of each group, text
    dispersion of the two long texts.
    Table 2, graph A against graph B: mean entropy of the 7 fields of people, of the fields of each of the three agents
    of B, and, as a control, of the 19 short fields of the other groups, whose agents are the same in A and B.
    Holm over all the comparisons of the model."""
    short = [f for f in fields if f["type"] != "long_text"]
    long = [f for f in fields if f["type"] == "long_text"]
    people = [f for f in short if f["group"] == "people"]
    R = cfg["repetitions"]
    length = {s["id"]: len(s["text"]) for s in samples}
    csv_rows = []
    out = run_dir / "report"
    out.mkdir(parents=True, exist_ok=True)
    for stp in pr["models"]:
        m = stp["id"]
        st, processed, fails = run.state_of(m, run_dir, samples, cfg, groups)
        ans = defaultdict(dict)
        for config in run.CONFIGS:
            for (x, r), rec in run.read_answers(run_dir, m, config, processed).items():
                ans[(x, config)][r] = rec["answers"]

        def complete_in(*configs):
            return [x["id"] for x in samples if all(len(ans.get((x["id"], c), {})) == R for c in configs)]

        def vals(x, config, f):
            return [run.value(f, a[node_of(config, f)][f["id"]]) for _, a in sorted(ans[(x, config)].items())]

        def raw(x, config, f):
            return [a[node_of(config, f)][f["id"]] for _, a in sorted(ans[(x, config)].items())]

        def compare(label, fn, a, b):
            used = complete_in(a, b)
            xa = [fn(s, a) for s in used]
            xb = [fn(s, b) for s in used]
            d = [p - q for p, q in zip(xa, xb) if not (math.isnan(p) or math.isnan(q))]
            lo, hi = run.bootstrap(d)
            return [label, a, b, len(used), run.mean(xa), run.mean(xb), run.mean(d), lo, hi,
                    sum(v > 1e-12 for v in d), sum(v < -1e-12 for v in d), run.sign_test(d)]

        group_mean = lambda fs: (lambda s, c: run.mean([run.entropy(vals(s, c, f)) for f in fs]))
        rows1 = []
        for g in GRAPHS:
            rows1.append(compare("Mean entropy of the 26 short fields", group_mean(short), "single", g))
            for gr in groups:
                fs = [f for f in short if f["group"] == gr]
                rows1.append(compare(f"Group {gr}: mean entropy of its {len(fs)} fields", group_mean(fs), "single", g))
            for f in long:
                rows1.append(compare(f"{f['id']}: text dispersion (1 - ROUGE-L)",
                                     lambda s, c, f=f: run.dispersion(raw(s, c, f)), "single", g))
        by_id = {f["id"]: f for f in fields}
        others = [f for f in short if f["group"] != "people"]
        rows2 = [compare(f"People: mean entropy of its {len(people)} fields", group_mean(people), *GRAPHS)]
        for a, ids in PEOPLE3.items():
            rows2.append(compare(f"Fields of the agent {a} of B ({len(ids)})", group_mean([by_id[i] for i in ids]), *GRAPHS))
        rows2.append(compare(f"Control: the {len(others)} short fields of the other groups (same agents in A and B)",
                             group_mean(others), *GRAPHS))
        tables = [("Single node against the graphs", "Difference = single minus the graph: positive when the graph is "
                   "more stable. A: rules; B: rules_people3.",
                   ["Measure", "Graph", "Samples", "single", "graph", "Difference", "95% CI",
                    "Samples more / less stable in the graph", "p (signs)", "p (Holm)"], rows1),
                  ("One people agent against three", "Difference = A (rules) minus B (rules_people3): positive when B "
                   "is more stable.",
                   ["Measure", "Graph", "Samples", "A", "B", "Difference", "95% CI",
                    "Samples more / less stable in B", "p (signs)", "p (Holm)"], rows2)]
        all_rows = rows1 + rows2
        for r, ph in zip(all_rows, run.holm([r[11] for r in all_rows])):
            r.append(ph)
        lines = [f"# The graph of the keyword rules on RealKIE charities. Model {m}\n",
                 f"- Samples: {len(samples)}; repetitions: {R}. Every comparison uses the samples with all the "
                 f"repetitions valid in the configurations it compares; their number is in its table.",
                 "- Entropy in bits with the Miller-Madow correction, mean over the samples. 95% intervals with bootstrap "
                 "over the samples; exact sign test over the samples, and its p-value corrected with the method of Holm "
                 f"over the {len(all_rows)} comparisons of this model.\n"]
        for title, intro, head, rows in tables:
            lines += [f"## {title}\n", intro + "\n", "| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
            for r in rows:
                lines.append(f"| {r[0]} | {r[2]} | {r[3]} | {run.f3(r[4])} | {run.f3(r[5])} | {run.f3(r[6])} | "
                             f"[{run.f3(r[7])}, {run.f3(r[8])}] | {r[9]}/{r[10]} | {r[11]:.3g} | {r[12]:.3g} |")
                csv_rows.append([m, title, r[0], r[1], r[2], r[3]] + [run.f3(v) for v in r[4:9]]
                                + [r[9], r[10], f"{r[11]:.3g}", f"{r[12]:.3g}"])
            lines.append("")

        lines.append("## Empty values\n")
        lines.append("A node that always answers empty is stable but does not do its work. Share of the values left "
                     "empty, over all the repetitions of the complete samples of each configuration.\n")
        lines.append("| Configuration | Samples | Empty values, 26 short fields | Empty values, 7 fields of people |\n"
                     "|---|---|---|---|")
        for config in run.CONFIGS:
            done = complete_in(config)
            v = [y for x in done for f in short for y in vals(x, config, f)]
            vp = [y for x in done for f in people for y in vals(x, config, f)]
            lines.append(f"| {config} | {len(done)} | {100 * sum(y == '' for y in v) / max(len(v), 1):.1f}% | "
                         f"{100 * sum(y == '' for y in vp) / max(len(vp), 1):.1f}% |")

        lines.append("\n## Failures\n")
        lines.append("Abandoned: repetitions whose last attempt failed. Left out: samples with an abandoned repetition, "
                     "which can never be complete; their mean length tells whether the long reports are the ones "
                     "missing. Failed attempts: answers of the model not valid. Service: errors of the service, "
                     "retried, which never leave a sample out.\n")
        lines.append(f"Mean length of all the samples: {run.mean(list(map(float, length.values()))):.0f} characters.\n")
        lines.append("| Configuration | Complete samples | Abandoned | Left out | Mean length of the left out | "
                     "Failed attempts | Service errors |\n|---|---|---|---|---|---|---|")
        for config in run.CONFIGS:
            s = st[config]
            lo_len = run.mean([float(length[x]) for x in s["left_out"]]) if s["left_out"] else float("nan")
            fc = [r for r in fails if r["config"] == config]
            lines.append(f"| {config} | {len(complete_in(config))} | {len(s['abandoned'])} | {len(s['left_out'])} | "
                         f"{'n/a' if math.isnan(lo_len) else f'{lo_len:.0f}'} | "
                         f"{sum(r['kind'] == 'model' for r in fc)} | "
                         f"{sum(r['kind'] in ('service', 'outage') for r in fc)} |")
        for g in GRAPHS:
            verdicts = [a["validate"]["valid"] for x in complete_in(g) for _, a in ans[(x, g)].items()]
            lines.append(f"\n- Records of {g} judged not valid by its node validate: {sum(not v for v in verdicts)} "
                         f"of {len(verdicts)}")
        (out / f"{m}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    with open(out / "metrics.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["model", "table", "measure", "config_a", "config_b", "samples", "mean_a", "mean_b", "difference",
                    "ci_low", "ci_high", "samples_b_more_stable", "samples_b_less_stable", "p_signs", "p_holm"])
        w.writerows(csv_rows)


# ----------------------------------------------------------------


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", choices=MODELS, help="only this model")
    ap.add_argument("--check", action="store_true", help="only writes the graphs and checks them")
    ap.add_argument("--report-only", action="store_true", help="only writes the report of the runs done so far")
    args = ap.parse_args()
    run.lock_folder()
    cfg = load_config()
    groups, fields = load_fields()
    names = [m["name"] for m in cfg["models"]]
    pr = json.loads(run.PROGRESS.read_text(encoding="utf-8")) if run.PROGRESS.exists() else run.new_progress(cfg)
    if [m["id"] for m in pr["models"]] != names:
        sys.exit("the models of progress.json differ from those of this benchmark: delete progress.json to start a new run")
    samples = run.load_samples(cfg)
    if args.report_only:
        if not pr.get("run"):
            sys.exit("no run in progress: nothing to measure")
        write_report(cfg, pr, HERE / pr["run"], samples, groups, fields)
        print(f"report in {pr['run']}/report", flush=True)
        return
    if args.check:
        if pr.get("run"):
            sys.exit("a run is in progress: its graphs are kept, --check would change them")
        write_graphs(cfg, groups, fields)
        return
    if pr["completed"]:
        print(f"the benchmark is completed: the results are in {pr['run']}. Delete progress.json to start a new run.",
              flush=True)
        return
    write_graphs(cfg, groups, fields)        # before creating anything: graphs not valid leave no trace
    if not pr.get("run"):
        pr["run"] = "results/run_" + datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    run_dir = HERE / pr["run"]
    for d in ("observability", "output"):
        (run_dir / BENCH_NAME / d).mkdir(parents=True, exist_ok=True)
    keep_or_compare(run_dir)
    run.save_progress(pr)
    run.signal.signal(run.signal.SIGINT, run.on_interrupt)
    log = run.Appender(run_dir / "run.log")
    for m in names:
        folder = run_dir / BENCH_NAME / "output" / m
        for p in sorted(folder.glob("*.jsonl")) + sorted(folder.glob("*.csv")):
            cut = repair(p)
            if cut:
                run.say(f"[{m}] {p.name}: an incomplete last line ({cut} characters) taken away; its run is done again",
                        log)
    R, n = cfg["repetitions"], len(samples)
    order = [names.index(args.model)] if args.model else range(len(names))
    run.say(f"run {pr['run']}: {n} reports, {R} repetitions, models {[names[i] for i in order]}", log)
    run.say("plan, for every model in this order:", log)
    for c in run.CONFIGS:
        run.say(f"  {c}: {n * R} repetitions, {PART[c]}", log)
    done, total, text = overview(cfg, run_dir, samples, groups, names)
    run.say(f"already done {done}/{total} repetitions | {text}", log)
    t0, t_before = time.time(), pr["time"]
    stop_watch = threading.Event()
    threading.Thread(target=watcher, args=(cfg, run_dir, samples, groups, names, log, stop_watch, t0),
                     daemon=True).start()
    for mi in order:
        if run.STOP.is_set():
            break
        if not args.model:
            pr["current_model"] = mi
            run.save_progress(pr)
        run.say(f"[{names[mi]}] start", log)
        run.run_model(cfg, pr, mi, run_dir, samples, groups, fields, log)
        pr["time"] = round(t_before + time.time() - t0, 1)
        run.save_progress(pr)
    stop_watch.set()
    left = {m: run.pending(m, run_dir, samples, cfg, groups) for m in names}
    pr["current_model"] = next((i for i, m in enumerate(names) if left[m]), len(names))
    pr["completed"] = all(v == 0 for v in left.values())
    run.save_progress(pr)
    write_report(cfg, pr, run_dir, samples, groups, fields)
    done, total, text = overview(cfg, run_dir, samples, groups, names)
    run.say(f"OVERALL {done}/{total} repetitions | {text}", log)
    if run.STOP.is_set():
        run.say("stopped: run the same command again to resume", log)
    elif pr["completed"]:
        run.say(f"completed: the report is in {pr['run']}/report", log)
    else:
        run.say(f"not completed, runs still to do: {left}. Run the same command again to resume them; the report so far "
                f"is in {pr['run']}/report", log)
    log.close()


if __name__ == "__main__":
    main()

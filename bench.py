"""Command line of the benchmarks of "Stability and Context Containment of LLM Agent Graphs".

The code, the graphs and the documentation of every test are in its folder, in clear. The saved results of the paper
(answers, logs, reports of the runs, kept copies of the code that ran) and the data are in paper_results.tar.xz, with
the sha256 of every file in paper_results.sha256.

    python3 bench.py                         # an interactive menu with the commands below
    python3 bench.py setup                   # builds paper_results/: the code and the archive, checked, read-only
    python3 bench.py list                    # the tests, the analyses without models, and the paper sections
    python3 bench.py run <test> [--model M]  # a new run of a test with the models, in a copy: runs/<test>-<time>/
    python3 bench.py run <test> [--model M] --prepare   # only makes the copy, to change its files before starting
    python3 bench.py resume runs/<folder>    # resumes a run that stopped, or starts a prepared one, in its copy
    python3 bench.py report <test>           # rewrites the report of the saved run in a copy, compared with the paper
    python3 bench.py report <test> --in runs/<folder>   # the report of a new run, in its copy
    python3 bench.py check <test>            # only writes the graphs and checks them with a-graph --check, in a copy
    python3 bench.py verify [<analysis> ...] # reruns the analyses without models in a copy, compared with the paper
    python3 bench.py clean [runs/<folder> ...] [--yes]   # deletes copies in runs/, after a question
    python3 bench.py pack                    # for the maintainer: builds the archive and its sha256

paper_results/ is never written after setup: every other command copies it into a new folder of runs/ (about 460 MB)
and works there. Only clean deletes copies: without names, those of report, check and verify; a copy made by run,
which holds the answers of a new run with the models, only when named. If paper_results/ already exists, setup only checks it
against paper_results.sha256. A run with Haiku needs ANTHROPIC_API_KEY in the environment; a run with the cloud models
of Ollama needs Ollama. Standard library only, besides PyYAML for the scripts of the tests. Linux or macOS (on Windows, WSL 2).
"""
import argparse
import datetime
import hashlib
import json
import os
import shutil
import signal
import stat
import subprocess
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "paper_results.tar.xz"
MANIFEST = ROOT / "paper_results.sha256"
PAPER = ROOT / "paper_results"
PARTIAL = ROOT / "paper_results.partial"
RUNS = ROOT / "runs"
AGRAPH_VERSION = "a-graph 0.14.0"

# the folders that go into the archive: every saved result and the data, relative to ROOT
ARCHIVED = (
    "benchmark-1-2/data",
    "benchmark-1-2/results",
    "benchmark-3/results",
    "benchmark-4/results",
    "benchmark-4-val/results",
    "classifier-pilot/results",
    "classifier-pilot/results-clef",
    "classifier-pilot/results-short",
    "context-test/results",
    "context-test/results-2",
    "context-test/results-medium",
    "multi-input-test/results",
    "rules-unseen/data",
    "split-graph-test/results",
    "split-line-test/results",
    "split-prompt-test/results",
    "val-windows/results",
)
# what setup does not copy from the folder in clear into paper_results/
NOT_COPIED = {ARCHIVE.name, MANIFEST.name, PAPER.name, PARTIAL.name, RUNS.name, Path(__file__).name, ".git",
              "__pycache__"}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def read_manifest():
    """{relative path: sha256} from paper_results.sha256 (the format of sha256sum)."""
    out = {}
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        digest, path = line.split("  ", 1)
        out[path] = digest
    return out


def check_files(base, manifest):
    """The files of the manifest under base that are missing or different."""
    bad = []
    for rel, digest in manifest.items():
        p = base / rel
        if not p.is_file():
            bad.append(f"missing: {rel}")
        elif sha256(p) != digest:
            bad.append(f"different: {rel}")
    return bad


def requirements():
    """Prints what the scripts need; stops only if PyYAML is missing."""
    v = sys.version_info
    note = "" if (v.major, v.minor) == (3, 12) else "  (tested with 3.12.3)"
    print(f"Python {v.major}.{v.minor}.{v.micro}{note}")
    try:
        import yaml
        print(f"PyYAML {yaml.__version__}")
    except ImportError:
        sys.exit("PyYAML is missing: pip install -r requirements.txt")
    exe = shutil.which("a-graph")
    if exe is None:
        print("a-graph: not in the PATH (needed only to run the models and for a-graph --check)")
    else:
        found = subprocess.run([exe, "--version"], capture_output=True, text=True).stdout.strip()
        note = "" if found == AGRAPH_VERSION else f"  (the runs of the paper used {AGRAPH_VERSION})"
        print(f"{found}{note}")


def make_read_only(base):
    for d, dirs, files in os.walk(base):
        for name in files:
            p = os.path.join(d, name)
            os.chmod(p, stat.S_IMODE(os.stat(p).st_mode) & ~0o222)
    for d, dirs, files in os.walk(base, topdown=False):
        os.chmod(d, stat.S_IMODE(os.stat(d).st_mode) & ~0o222)


def copy_code(dest):
    """Copies the folder in clear into dest, without the archived folders and what NOT_COPIED names."""
    archived = {ROOT / a for a in ARCHIVED}

    def ignore(folder, names):
        return [n for n in names if n in NOT_COPIED or Path(folder, n) in archived]

    dest.mkdir()
    for p in sorted(ROOT.iterdir()):
        if p.name in NOT_COPIED:
            continue
        if p.is_dir():
            shutil.copytree(p, dest / p.name, ignore=ignore)
        else:
            shutil.copy2(p, dest / p.name)


def setup(args):
    requirements()
    if not ARCHIVE.is_file() or not MANIFEST.is_file():
        sys.exit(f"{ARCHIVE.name} and {MANIFEST.name} must be in {ROOT}")
    manifest = read_manifest()
    if PAPER.exists():
        print(f"{PAPER.name}/ exists: checking its {len(manifest)} files against {MANIFEST.name}")
        bad = check_files(PAPER, manifest)
        for b in bad:
            print("  " + b)
        if bad:
            sys.exit(f"{len(bad)} files do not match")
        print("all identical")
        return
    if PARTIAL.exists():
        sys.exit(f"{PARTIAL.name}/ is left from a setup that stopped: delete it, then run setup again")

    print(f"reading {ARCHIVE.name} ({ARCHIVE.stat().st_size / 2**20:.1f} MB)")
    with tarfile.open(ARCHIVE, "r:xz") as tar:
        members = tar.getmembers()
        names = {m.name for m in members if m.isfile()}
        wrong = [m.name for m in members
                 if not (m.isfile() or m.isdir()) or not any(m.name == a or m.name.startswith(a + "/") for a in ARCHIVED)]
        if wrong or names != set(manifest):
            sys.exit(f"the archive does not match {MANIFEST.name}: {len(wrong)} members outside the archived folders "
                     f"or not files; {len(names - set(manifest))} not in the list, {len(set(manifest) - names)} missing")
        print(f"copying the code into {PARTIAL.name}/")
        copy_code(PARTIAL)
        print(f"extracting {len(names)} files")
        tar.extractall(PARTIAL, filter="data")
    print(f"checking {len(manifest)} files against {MANIFEST.name}")
    bad = check_files(PARTIAL, manifest)
    if bad:
        for b in bad[:20]:
            print("  " + b)
        sys.exit(f"{len(bad)} files do not match: {PARTIAL.name}/ left as it is, {PAPER.name}/ not made")
    make_read_only(PARTIAL)
    PARTIAL.rename(PAPER)
    print(f"{PAPER.name}/ ready, read-only: {len(manifest)} saved files, all identical")


def pack(args):
    missing = [a for a in ARCHIVED if not (ROOT / a).is_dir()]
    if missing:
        sys.exit(f"missing in the folder in clear: {', '.join(missing)}")
    if ARCHIVE.exists() and not args.overwrite:
        sys.exit(f"{ARCHIVE.name} exists: pass --overwrite to build it again")
    files = sorted(str(p.relative_to(ROOT)) for a in ARCHIVED for p in (ROOT / a).rglob("*")
                   if p.is_file() and "__pycache__" not in p.parts)
    links = [str(p.relative_to(ROOT)) for a in ARCHIVED for p in (ROOT / a).rglob("*") if p.is_symlink()]
    if links:
        sys.exit(f"links are not archived: {links[:5]}")

    def clean(info):                       # same archive whoever builds it: no owner, no group
        info.uid = info.gid = 0
        info.uname = info.gname = ""
        return info

    tmp_archive, tmp_manifest = ARCHIVE.with_suffix(".xz.partial"), MANIFEST.with_suffix(".sha256.partial")
    print(f"{len(files)} files in {len(ARCHIVED)} folders")
    with tarfile.open(tmp_archive, "w:xz", preset=6, format=tarfile.PAX_FORMAT) as tar:
        dirs = set(ARCHIVED)                      # the archived folders and the folders inside them, not their parents
        for f in files:
            root = next(a for a in ARCHIVED if f.startswith(a + "/"))
            parts = Path(f).parent.parts
            for i in range(len(Path(root).parts), len(parts) + 1):
                dirs.add(str(Path(*parts[:i])))
        for d in sorted(dirs):
            tar.add(ROOT / d, arcname=d, recursive=False, filter=clean)
        for f in files:
            tar.add(ROOT / f, arcname=f, recursive=False, filter=clean)
    with open(tmp_manifest, "w", encoding="utf-8") as out:
        for f in files:
            out.write(f"{sha256(ROOT / f)}  {f}\n")
    tmp_archive.replace(ARCHIVE)
    tmp_manifest.replace(MANIFEST)
    print(f"{ARCHIVE.name}: {ARCHIVE.stat().st_size / 2**20:.1f} MB, sha256 {sha256(ARCHIVE)}")
    print(f"{MANIFEST.name}: {len(files)} files")


# ---------------------------------------------------------------- the tests and the analyses

# A test with the models. folder: where its script runs; run: the arguments of a new run; report: the arguments that
# rewrite its report from the saved answers (one list per command); fresh: what a new run must not find in the copy
# (moved aside to <name>.paper, never deleted); model: whether the script takes --model.
TESTS = {
    "benchmark-1-2": dict(paper="§6.1, §6.2, §6.7: benchmarks 1 and 2", folder="benchmark-1-2", script="run.py",
                          run=[], report=[["--resume-only"]], check=None, fresh=["benchmark_progress.json"]),
    "benchmark-3": dict(paper="§6.2, §6.5–§6.7: benchmark 3", folder="benchmark-3", script="run_v4.py",
                        run=[], report=[["--report-only"]], check=["--check"], fresh=["progress.json"]),
    "benchmark-4": dict(paper="§6.4, §6.5, §6.7: benchmark 4", folder="benchmark-4", script="run_rules.py",
                        run=[], report=[["--report-only"]], check=["--check"], fresh=["progress.json"]),
    "multi-input": dict(paper="§6.3: the agent people of benchmark 3 on every input split gave it (Haiku)",
                        folder="multi-input-test", script="run_multi.py", run=[],
                        report=[["--report-only"], ["--report-only", "--report-name", "report-threshold.md"]],
                        check=None, fresh=["results/haiku-5.5-cloud"]),
    "multi-input-random": dict(paper="§6.3: the same calls in random order (Haiku)",
                               folder="multi-input-test", script="run_multi.py",
                               run=["--random-order", "--out", "haiku-5.5-cloud-random", "--compare", "haiku-5.5-cloud"],
                               report=None, check=None, fresh=["results/haiku-5.5-cloud-random"]),
    "multi-input-gemma": dict(paper="§6.3: people with gemma, random order", folder="multi-input-test",
                              script="run_multi.py",
                              run=["--model", "gemma4-31b-cloud", "--random-order", "--out", "gemma4-31b-cloud-random"],
                              report=None, check=None, fresh=["results/gemma4-31b-cloud-random"]),
    "multi-input-finances": dict(paper="§6.3: finances with Haiku, random order", folder="multi-input-test",
                                 script="run_multi.py",
                                 run=["--agent", "finances", "--random-order", "--out",
                                      "haiku-5.5-cloud-finances-random"],
                                 report=None, check=None, fresh=["results/haiku-5.5-cloud-finances-random"]),
    "val-windows": dict(paper="§6.2: benchmark 3 window coverage on the validation partition (split only)",
                        folder="val-windows", script="run_val.py", run=[], report=[["--report-only"]],
                        check=["--check"], fresh=["results/gemma4-31b-cloud", "results/haiku-5.5-cloud"]),
    "benchmark-4-val": dict(paper="§6.4, §6.5, §6.7: single node against graph A of benchmark 4 on the validation partition",
                            folder="benchmark-4-val", script="run_val_rules.py", run=[], report=[["--report-only"]],
                            check=["--check"], fresh=["results/gemma4-31b-cloud", "results/haiku-5.5-cloud"]),
}
# the reports of the three variants of multi-input are rewritten with the same options as their runs
for _name in ("multi-input-random", "multi-input-gemma", "multi-input-finances"):
    TESTS[_name]["report"] = [TESTS[_name]["run"] + ["--report-only"]]
for _name, _t in TESTS.items():                 # the variants of multi-input fix their model in their arguments
    _t["model"] = not _name.startswith("multi-input")
# the models each test calls, in the order its script runs them
GEMMA, HAIKU, GPT_OSS = "gemma4-31b-cloud", "haiku-5.5-cloud", "gpt-oss-20b-cloud"
for _name, _models in {"benchmark-1-2": [GPT_OSS, GEMMA, HAIKU], "multi-input": [HAIKU], "multi-input-random": [HAIKU],
                       "multi-input-gemma": [GEMMA], "multi-input-finances": [HAIKU]}.items():
    TESTS[_name]["models"] = _models
for _t in TESTS.values():
    _t.setdefault("models", [GEMMA, HAIKU])

# The analyses without models that verify reruns: name, folder, command, file that takes its standard output (or None),
# and the differences from the saved files that the README of the folder already declares (empty: none expected).
PY = sys.executable
ANALYSES = [
    ("fixed-input-tokens", "fixed-input-tokens", [PY, "fixed_input_tokens.py"], "out.txt", ""),
    ("split-variation", "split-variation", [PY, "split_variation.py"], "out.txt", ""),
    ("window-coverage", "split-variation", [PY, "window_coverage.py"], "window_coverage_out.txt", ""),
    ("split-line-test", "split-line-test", [PY, "test_split_line.py", "--report-only"], None, ""),
    ("split-line-test-medium", "split-line-test", [PY, "test_split_line.py", "--medium", "--report-only"], None, ""),
    ("debug-calls", "split-prompt-test", [PY, "debug_calls.py"], "debug_calls_out.txt", ""),
    *[(f"split-prompt-{v}", "split-prompt-test", [PY, "test_split.py", "--prompt", v, "--report-only"], None, "")
      for v in ("v1", "v2", "v3", "v4", "v5")],
    ("split-prompt-v4-debug", "split-prompt-test",
     [PY, "test_split.py", "--prompt", "v4", "--model", "gpt-oss-20b-cloud", "--debug", "--report-only"], None, ""),
    ("split-graph-test", "split-graph-test", [PY, "test_split_graph.py", "--report-only"], None, ""),
    ("context-test", "context-test", [PY, "test_context.py", "--second", "--report-only"], None, ""),
    ("single-vs-fixed", "benchmark-3", [PY, "single_vs_fixed.py"], None, ""),
    ("empties-fixed", "benchmark-3", [PY, "empties_fixed.py"], "empties_fixed_out.txt", ""),
    ("empties", "benchmark-4", [PY, "empties.py"], "empties_out.txt", ""),
    ("check-run", "benchmark-4", [PY, "check_run.py"], "check_run_out.txt", ""),
    ("year-swaps", "benchmark-4", [PY, "check_year_swaps.py"], "check_year_swaps_out.txt", ""),
    ("long-texts", "benchmark-4", [PY, "long_texts.py"], "long_texts_out.txt", ""),
    ("long-texts-benchmark-1", "long-texts-benchmark-1", [PY, "long_texts_b1.py"], "long_texts_b1_out.txt", ""),
    ("range-measure", "range-measure", [PY, "range_measure.py"], None, ""),
    ("overlap-count", "overlap-count", [PY, "overlap_count.py"], "out.txt", ""),
    ("multi-input-self-test", "multi-input-test", [PY, "run_multi.py", "--self-test"], None, ""),
    ("reference-text", "multi-input-test", [PY, "reference_text.py"], "reference_text_out.txt", ""),
    ("rules-unseen", "rules-unseen", [PY, "rules_unseen.py"], "out.txt", ""),
    ("classifier-pilot", "classifier-pilot", [PY, "pilot.py", "--report"], None,
     "report.md: one line of input tokens more (classifier-pilot/README.md)"),
    ("classifier-pilot-clef", "classifier-pilot", [PY, "pilot.py", "--report", "--clef"], None, ""),
    ("classifier-pilot-short", "classifier-pilot", [PY, "pilot.py", "--report", "--short"], None,
     "report-short.md: one line of input tokens more (classifier-pilot/README.md)"),
    ("clef-rules", "classifier-pilot", [PY, "clef_rules.py"], "clef_rules_out.txt", ""),
    ("check-kept", ".", [PY, "check_kept.py"], "check_kept_out.txt", ""),
    ("permutation-test", "permutation-test", [PY, "permutation_test.py"], "out.txt", ""),
    ("list-candidates", "annotation-agreement", [PY, "list_candidates.py"], None, ""),
    ("annotation-agreement", "annotation-agreement", [PY, "annotation_agreement.py"], None, ""),
    ("response-disagreement", "response-disagreement", [PY, "response_disagreement.py"], None, ""),
    ("context-features-count", "context-features", [PY, "context_features.py", "--count"], "out_count.txt", ""),
    ("context-features", "context-features", [PY, "context_features.py"], "out.txt", ""),
]
# the reports of the saved runs, rewritten from their answers, are analyses without models too
DECLARED = {"report-benchmark-4-val": "report.md: the folder names (benchmark-4-val/README.md)",
            "report-multi-input": "report.md: kept as written on 5 December, before the lines of the precision "
                                  "threshold; the current script writes them, as in report-threshold.md "
                                  "(multi-input-test/README.md)"}
LOCKS = {".run.lock", ".lock"}                  # made by the scripts at every start; not results
for _name, _t in TESTS.items():
    for _i, _extra in enumerate(_t["report"] or []):
        _label = f"report-{_name}" + (f"-{_i + 1}" if _i else "")
        ANALYSES.append((_label, _t["folder"], [PY, _t["script"], *_extra], None, DECLARED.get(_label, "")))


def need_paper():
    if not PAPER.is_dir():
        sys.exit(f"{PAPER.name}/ is missing: run python3 bench.py setup first")


def new_copy(label):
    """A writable copy of paper_results/ in a new folder of runs/."""
    need_paper()
    dest = RUNS / f"{label}-{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S-%f')}"
    if dest.exists():
        sys.exit(f"{dest} exists")
    RUNS.mkdir(exist_ok=True)
    print(f"copying {PAPER.name}/ into {dest.relative_to(ROOT)}/")
    shutil.copytree(PAPER, dest, symlinks=True)
    for d, dirs, files in os.walk(dest):
        os.chmod(d, stat.S_IMODE(os.stat(d).st_mode) | stat.S_IWUSR)
        for name in files:
            p = os.path.join(d, name)
            os.chmod(p, stat.S_IMODE(os.stat(p).st_mode) | stat.S_IWUSR)
    return dest


def call(argv, cwd, stdout=None):
    """Runs a command; Ctrl+C reaches the command (the scripts stop gracefully), not this script."""
    out = open(stdout, "w", encoding="utf-8") if stdout else None
    try:
        proc = subprocess.Popen(argv, cwd=cwd, stdout=out)
        old = signal.signal(signal.SIGINT, lambda *a: None)
        try:
            return proc.wait()
        finally:
            signal.signal(signal.SIGINT, old)
    finally:
        if out:
            out.close()


def snapshot(base):
    out = {}
    for d, dirs, files in os.walk(base):
        dirs[:] = [x for x in dirs if x != "__pycache__"]
        for name in files:
            if name in LOCKS:
                continue
            p = Path(d, name)
            st = p.stat()
            out[str(p.relative_to(base))] = (st.st_mtime_ns, st.st_size)
    return out


def compare(base, before):
    """The files written since the snapshot, each compared with paper_results/: (path, state)."""
    after = snapshot(base)
    rows = []
    for rel in sorted(after):
        if before.get(rel) == after[rel]:
            continue
        paper = PAPER / rel
        if not paper.is_file():
            rows.append((rel, "new"))
        else:
            rows.append((rel, "identical" if sha256(paper) == sha256(base / rel) else "DIFFERENT"))
    rows += [(rel, "deleted") for rel in sorted(set(before) - set(after))]
    return rows


def test_of(name):
    if name not in TESTS:
        sys.exit(f"unknown test {name}: python3 bench.py list")
    return TESTS[name]


def run_cmd(args):
    t = test_of(args.test)
    argv = [PY, t["script"], *t["run"]]
    if args.model:
        if not t["model"]:
            sys.exit(f"{args.test} fixes its model: see python3 bench.py list")
        argv += ["--model", args.model]
    dest = new_copy(args.test)
    folder = dest / t["folder"]
    for rel in t["fresh"]:
        p = folder / rel
        if p.exists():
            p.rename(p.with_name(p.name + ".paper"))
            print(f"moved aside: {t['folder']}/{rel} -> {rel}.paper (the saved run, still in {PAPER.name}/)")
    record = dict(test=args.test, folder=t["folder"], argv=argv[1:], created=dest.name)
    (dest / "bench_run.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    if getattr(args, "prepare", False):
        print(f"prepared, nothing started: change the files of the test in {folder.relative_to(ROOT)}/ "
              f"(for another model, see Changing the model in README.md), then start it with: "
              f"python3 bench.py resume {dest.relative_to(ROOT)}")
        return
    print(f"in {folder.relative_to(ROOT)}: python3 {' '.join(argv[1:])}")
    code = call(argv, folder)
    print(f"exit {code}; resume with: python3 bench.py resume {dest.relative_to(ROOT)}")
    sys.exit(code)


def resume_cmd(args):
    dest = Path(args.folder).resolve()
    if RUNS.resolve() not in dest.parents:
        sys.exit(f"{args.folder} is not a folder of {RUNS.name}/")
    rec = json.loads((dest / "bench_run.json").read_text(encoding="utf-8"))
    folder = dest / rec["folder"]
    print(f"in {folder.relative_to(ROOT)}: python3 {' '.join(rec['argv'])}")
    sys.exit(call([PY, *rec["argv"]], folder))


def report_cmd(args):
    t = test_of(args.test)
    if not t["report"]:
        sys.exit(f"{args.test} has no report command")
    if args.into:
        dest = Path(args.into).resolve()
        if RUNS.resolve() not in dest.parents:
            sys.exit(f"{args.into} is not a folder of {RUNS.name}/")
    else:
        dest = new_copy(f"report-{args.test}")
    folder = dest / t["folder"]
    before = snapshot(dest)
    for extra in t["report"]:
        print(f"in {folder.relative_to(ROOT)}: python3 {t['script']} {' '.join(extra)}")
        code = call([PY, t["script"], *extra], folder)
        if code:
            sys.exit(f"exit {code}")
    print("files written, compared with the saved run of the paper:")
    for rel, state in compare(dest, before):
        print(f"  {state:10} {rel}")


def check_cmd(args):
    t = test_of(args.test)
    if not t["check"]:
        sys.exit(f"{args.test} has no --check: its script checks its graphs at the start of every run")
    dest = new_copy(f"check-{args.test}")
    # Graph generation refuses to overwrite an existing run. Preserve its
    # progress file in this disposable copy, as for a fresh model run.
    if "progress.json" in t["fresh"]:
        progress = dest / t["folder"] / "progress.json"
        if progress.exists():
            progress.rename(progress.with_suffix(".json.paper"))
    env = dict(os.environ)
    env.setdefault("ANTHROPIC_API_KEY", "placeholder-for-a-graph-check")   # --check needs it set, to any value
    folder = dest / t["folder"]
    print(f"in {folder.relative_to(ROOT)}: python3 {t['script']} {' '.join(t['check'])}")
    proc = subprocess.run([PY, t["script"], *t["check"]], cwd=folder, env=env)
    sys.exit(proc.returncode)


def declared_change(name, rel, dest):
    """Match the exact expected bytes for each historical report exception."""
    original = PAPER / rel
    if name == "report-benchmark-4-val" and rel in {
        f"benchmark-4-val/results/{model}/report.md"
        for model in ("gemma4-31b-cloud", "haiku-5.5-cloud")
    }:
        expected = original.read_bytes().replace(b"rules-graph/", b"benchmark-4/")
    elif name == "report-multi-input" and rel == "multi-input-test/results/haiku-5.5-cloud/report.md":
        expected = original.with_name("report-threshold.md").read_bytes()
    elif (name, rel) in {
        ("classifier-pilot", "classifier-pilot/report.md"),
        ("classifier-pilot-short", "classifier-pilot/report-short.md"),
    }:
        lines = original.read_bytes().splitlines(keepends=True)
        if name == "classifier-pilot":
            lines.insert(25, b"- Input tokens: 2,390,475 in all, 245 per call\n")
            lines.insert(14, b"- Input tokens: 1,961,082 in all, 201 per call\n")
        else:
            lines.insert(14, b"- Input tokens: 406,618 in all, 125 per call\n")
        expected = b"".join(lines)
    else:
        return False
    return (dest / rel).read_bytes() == expected


def verify_cmd(args):
    chosen = ANALYSES
    if args.analyses:
        names = {a[0] for a in ANALYSES}
        unknown = [n for n in args.analyses if n not in names]
        if unknown:
            sys.exit(f"unknown analyses {unknown}: python3 bench.py list")
        chosen = [a for a in ANALYSES if a[0] in args.analyses]
    dest = new_copy("verify")
    lines, failed, different = [], 0, 0
    for name, folder, argv, stdout, expected in chosen:
        cwd = dest / folder
        before = snapshot(dest)
        start = datetime.datetime.now()
        print(f"== {name}: in {folder}: {' '.join(['python3', *argv[1:]])}" + (f" > {stdout}" if stdout else ""),
              flush=True)
        code = call(argv, cwd, cwd / stdout if stdout else None)
        rows = compare(dest, before)
        secs = (datetime.datetime.now() - start).seconds
        head = f"== {name} ({secs} s): " + ("ok" if code == 0 else f"EXIT {code}")
        failed += code != 0
        lines.append(head)
        for rel, state in rows:
            if state == "DIFFERENT" and expected and declared_change(name, rel, dest):
                state = f"different, declared: {expected.split(': ', 1)[1]}"
            elif state in {"DIFFERENT", "new", "deleted"}:
                different += 1
            lines.append(f"   {state:10} {rel}")
        print("\n".join(lines[-1 - len(rows):]), flush=True)
    summary = (f"{len(chosen)} analyses; {failed} with an error; {different} files different from the paper "
               f"beyond those declared")
    lines.append(summary)
    (dest / "verify.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(summary)
    print(f"written in {(dest / 'verify.txt').relative_to(ROOT)}")
    sys.exit(1 if failed or different else 0)


def folder_size(path):
    return sum(p.stat().st_size for p in path.rglob("*") if p.is_file() and not p.is_symlink())


def remove_tree(path):
    """Deletes a folder made by this script, making its files writable first."""
    for d, dirs, files in os.walk(path):
        os.chmod(d, stat.S_IMODE(os.stat(d).st_mode) | stat.S_IWUSR | stat.S_IXUSR | stat.S_IRUSR)
    shutil.rmtree(path)


def clean_cmd(args):
    """Deletes copies in runs/. Without names: the copies of report, check and verify, and a paper_results.partial/
    left by a setup that stopped. The copies of run hold the answers of new runs with the models: they are deleted
    only when named. paper_results/ is never deleted."""
    if args.folders:
        targets = []
        for f in args.folders:
            p = Path(f).resolve()
            if p.parent != RUNS.resolve() or not p.is_dir():
                sys.exit(f"{f} is not a folder of {RUNS.name}/")
            targets.append(p)
    else:
        targets = [p for p in sorted(RUNS.iterdir()) if p.is_dir() and not (p / "bench_run.json").exists()] \
            if RUNS.is_dir() else []
        if PARTIAL.is_dir():
            targets.append(PARTIAL)
        kept = [p for p in sorted(RUNS.iterdir()) if (p / "bench_run.json").exists()] if RUNS.is_dir() else []
        for p in kept:
            print(f"kept (a new run with the models; name it to delete it): {p.relative_to(ROOT)}")
    if not targets:
        print("nothing to delete")
        return
    total = 0
    for p in targets:
        size = folder_size(p)
        total += size
        kind = "a new run with the models" if (p / "bench_run.json").exists() else "a copy"
        print(f"to delete: {p.relative_to(ROOT)}  ({size / 2**20:.0f} MB, {kind})")
    if not args.yes:
        if not sys.stdin.isatty():
            sys.exit("nothing deleted: pass --yes to delete without a question")
        if input(f"delete {len(targets)} folders, {total / 2**20:.0f} MB? [y/N] ").strip().lower() not in ("y", "yes"):
            print("nothing deleted")
            return
    for p in targets:
        remove_tree(p)
        print(f"deleted: {p.relative_to(ROOT)}")


def list_cmd(args):
    print("Tests with models (bench.py run / report / check <test>):")
    for name, t in TESTS.items():
        opts = [o for o, on in (("run", True), ("report", t["report"]), ("check", t["check"]),
                                ("--model", t["model"])) if on]
        print(f"  {name:22} {t['paper']}  [{', '.join(opts)}]")
    print("\nAnalyses without models (bench.py verify [<analysis> ...]):")
    for name, folder, argv, stdout, expected in ANALYSES:
        print(f"  {name:28} {folder}: python3 {' '.join(argv[1:])}" + (f" > {stdout}" if stdout else ""))


# ---------------------------------------------------------------- the interactive menu

def ask(prompt, options, back="back"):
    """A numbered choice; returns the chosen item, or None for 0 (back)."""
    for i, (label, _) in enumerate(options, 1):
        print(f"  {i:2}) {label}")
    print(f"   0) {back}")
    while True:
        answer = input(f"{prompt} [0-{len(options)}]: ").strip()
        if answer.isdigit() and 0 <= int(answer) <= len(options):
            return None if answer == "0" else options[int(answer) - 1][1]
        print("  a number of the list, please")


def yes(prompt):
    return input(f"{prompt} [y/N]: ").strip().lower() in ("y", "yes")


def choose_test(with_key=None):
    names = [n for n, t in TESTS.items() if with_key is None or t[with_key]]
    return ask("Test", [(f"{n:22} {TESTS[n]['paper']}", n) for n in names])


def menu_run():
    name = choose_test()
    if not name:
        return
    t = TESTS[name]
    model = None
    if t["model"]:
        model = ask("Models", [("all, in the order of the script: " + ", ".join(t["models"]), "all")]
                    + [(m, m) for m in t["models"]])
        if not model:
            return
        model = None if model == "all" else model
    models = [model] if model else t["models"]
    if yes("Only prepare the copy, to change its files before starting (for another model: Changing the model, "
           "README.md)"):
        run_cmd(argparse.Namespace(test=name, model=model, prepare=True))
        return
    print(f"\nThis runs {name} with {', '.join(models)}: it calls the models, which costs money and time.")
    if HAIKU in models and not os.environ.get("ANTHROPIC_API_KEY"):
        print("ANTHROPIC_API_KEY is not set: Haiku would fail. Set it, then start bench.py again.")
        return
    if any(m != HAIKU for m in models):
        print("The models of Ollama need Ollama running at http://localhost:11434, with access to its cloud models.")
    print(f"It works on a new copy in {RUNS.name}/; {PAPER.name}/ is not touched.")
    if yes("Start"):
        run_cmd(argparse.Namespace(test=name, model=model))


def menu_resume():
    folders = [p for p in sorted(RUNS.iterdir()) if (p / "bench_run.json").exists()] if RUNS.is_dir() else []
    if not folders:
        print("no run to resume in runs/")
        return
    options = []
    for p in folders:
        rec = json.loads((p / "bench_run.json").read_text(encoding="utf-8"))
        options.append((f"{p.name}   ({' '.join(rec['argv'])})", p))
    p = ask("Run", options)
    if p and yes(f"Resume {p.name}: it calls the models again"):
        resume_cmd(argparse.Namespace(folder=str(p)))


def menu_report():
    name = choose_test("report")
    if not name:
        return
    where = ask("Which answers", [("the saved run of the paper (in a new copy, compared with the paper)", "paper"),
                                  ("a new run of runs/", "new")])
    if where == "paper":
        report_cmd(argparse.Namespace(test=name, into=None))
    elif where == "new":
        folders = [p for p in sorted(RUNS.iterdir()) if (p / "bench_run.json").exists()
                   and json.loads((p / "bench_run.json").read_text(encoding="utf-8"))["test"] == name] \
            if RUNS.is_dir() else []
        if not folders:
            print(f"no new run of {name} in runs/")
            return
        p = ask("Run", [(f.name, f) for f in folders])
        if p:
            report_cmd(argparse.Namespace(test=name, into=str(p)))


def menu_verify():
    how = ask("Analyses without models", [(f"all {len(ANALYSES)} (about 65 minutes on the machine of the paper)", "all"),
                                          ("one of them", "one")])
    if how == "all":
        verify_cmd(argparse.Namespace(analyses=[]))
    elif how == "one":
        name = ask("Analysis", [(f"{a[0]:28} {a[1]}", a[0]) for a in ANALYSES])
        if name:
            verify_cmd(argparse.Namespace(analyses=[name]))


def menu_check():
    name = choose_test("check")
    if name:
        check_cmd(argparse.Namespace(test=name))


def menu_clean():
    which = ask("Clean", [("the copies of report, check and verify", "copies"), ("one folder of runs/", "one")])
    if which == "copies":
        clean_cmd(argparse.Namespace(folders=[], yes=False))
    elif which == "one":
        folders = sorted(p for p in RUNS.iterdir() if p.is_dir()) if RUNS.is_dir() else []
        if not folders:
            print("runs/ is empty")
            return
        p = ask("Folder", [(f.name + ("   (a new run with the models)" if (f / "bench_run.json").exists() else ""), f)
                           for f in folders])
        if p:
            clean_cmd(argparse.Namespace(folders=[str(p)], yes=False))


def menu():
    actions = [
        ("Set up or check paper_results/", lambda: setup(None)),
        ("List the tests and the analyses", lambda: list_cmd(None)),
        ("Verify the analyses without models", menu_verify),
        ("Rewrite the report of a test", menu_report),
        ("Check the graphs of a test (a-graph --check)", menu_check),
        ("Run a test with the models", menu_run),
        ("Resume a run", menu_resume),
        ("Clean runs/", menu_clean),
    ]
    while True:
        state = "ready" if PAPER.is_dir() else "missing: choose 1 first"
        n_runs = len([p for p in RUNS.iterdir() if p.is_dir()]) if RUNS.is_dir() else 0
        print(f"\n== a-graph benchmarks ==  paper_results/: {state}; folders in runs/: {n_runs}")
        action = ask("Choice", actions, back="exit")
        if action is None:
            return
        try:
            action()
        except SystemExit as e:              # the commands stop with sys.exit: back to the menu
            if e.code not in (None, 0):
                print(e.code if isinstance(e.code, str) else f"exit {e.code}")
        input("\nEnter to go back to the menu ")


def main():
    sys.stdout.reconfigure(line_buffering=True)     # the lines of this script before those of the scripts it runs
    if len(sys.argv) == 1:
        if not sys.stdin.isatty():
            sys.exit("no command: python3 bench.py --help (the menu needs a terminal)")
        try:
            menu()
        except (KeyboardInterrupt, EOFError):
            print()
        return
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("setup", help="build paper_results/ from the archive, or check it if it exists").set_defaults(go=setup)
    sub.add_parser("list", help="the tests and the analyses").set_defaults(go=list_cmd)
    p = sub.add_parser("run", help="a new run of a test with the models, in a copy")
    p.add_argument("test")
    p.add_argument("--model", help="one model only, where the script allows it")
    p.add_argument("--prepare", action="store_true",
                   help="only make the copy, without starting: change its files, then bench.py resume runs/<folder>")
    p.set_defaults(go=run_cmd)
    p = sub.add_parser("resume", help="resume a run in its copy")
    p.add_argument("folder", help="runs/<folder> made by bench.py run")
    p.set_defaults(go=resume_cmd)
    p = sub.add_parser("report", help="rewrite the report of a test in a copy, compared with the paper")
    p.add_argument("test")
    p.add_argument("--in", dest="into", help="runs/<folder> of a new run, instead of a copy of the saved run")
    p.set_defaults(go=report_cmd)
    p = sub.add_parser("check", help="write the graphs of a test and check them with a-graph --check, in a copy")
    p.add_argument("test")
    p.set_defaults(go=check_cmd)
    p = sub.add_parser("verify", help="rerun the analyses without models in a copy, compared with the paper")
    p.add_argument("analyses", nargs="*")
    p.set_defaults(go=verify_cmd)
    p = sub.add_parser("clean", help="delete the copies in runs/ (new runs with the models only when named)")
    p.add_argument("folders", nargs="*", help="runs/<folder> to delete; none: the copies of report, check, verify")
    p.add_argument("--yes", action="store_true", help="delete without asking")
    p.set_defaults(go=clean_cmd)
    p = sub.add_parser("pack", help="build the archive and its sha256 from the folders in clear (maintainer)")
    p.add_argument("--overwrite", action="store_true", help="build them again if they exist")
    p.set_defaults(go=pack)
    args = ap.parse_args()
    args.go(args)


if __name__ == "__main__":
    main()

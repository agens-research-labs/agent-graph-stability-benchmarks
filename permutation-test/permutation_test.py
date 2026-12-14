#!/usr/bin/env python3
"""Paired permutation test (sign flips) beside the sign test, on the differences of the reports of benchmarks 1 to 4
and of the replica of benchmark 4 on the validation partition. Model-free; protocol in README.md.

    python3 permutation_test.py > out.txt

The differences are not computed again here: the functions that wrote the reports are called on the saved answers,
with sign_test and holm of their copy of run.py wrapped to record what they receive. What those functions write is
kept in memory, compared byte by byte with the saved reports, and never written. Nothing in the results changes: the
md5 of every file of the four benchmark folders is checked before and after.
"""
import builtins
import contextlib
import hashlib
import importlib.util
import io
import json
import math
import pathlib
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FOLDERS = [ROOT / "benchmark-1-2", ROOT / "benchmark-3", ROOT / "benchmark-4", ROOT / "benchmark-4-val"]
SEED = 20261214
N_PERM = 10_000
TIE = 1e-12                       # the tolerance of run.sign_test
SIZES = {"Benchmark 1": 11, "Benchmark 2": 14, "Benchmark 3": 14, "Benchmark 4": 21,
         "Benchmark 4, validation replica": 8}


def fail(text):
    sys.exit("CONTROL FAILED, nothing measured: " + text)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def snapshot():
    out = {}
    for folder in FOLDERS:
        for p in sorted(folder.rglob("*")):
            # the locks the scripts make at every start and the caches of Python are not results (bench.py: LOCKS)
            if p.is_file() and p.name not in (".run.lock", ".lock") and "__pycache__" not in p.parts:
                out[str(p)] = hashlib.md5(p.read_bytes()).hexdigest()
    return out


# ---------------------------------------------------------------- recording

class Recorder:
    """Wraps sign_test and holm of one copy of run.py. Every call of sign_test: the differences and what the calling
    compare() knows (label, configurations, reports, bootstrap interval). Every call of holm: the p-values it receives
    and returns, and the model and benchmark of the caller."""

    def __init__(self, run, bench_of, model_of):
        self.run, self.bench_of, self.model_of = run, bench_of, model_of
        self.calls, self.families = [], []
        self._sign, self._holm = run.sign_test, run.holm
        run.sign_test, run.holm = self.sign_test, self.holm

    def sign_test(self, diff):
        p = self._sign(diff)
        loc = sys._getframe(1).f_locals
        used = loc.get("used")
        self.calls.append({"d": list(diff), "p": p, "label": loc.get("label"), "a": loc.get("a"), "b": loc.get("b"),
                           "used": len(used) if used is not None else None, "lo": loc.get("lo"), "hi": loc.get("hi"),
                           "family": None})
        return p

    def holm(self, ps):
        out = self._holm(ps)
        loc = sys._getframe(1).f_locals
        k = len(ps)
        starts = [i for i in range(len(self.calls) - k + 1)
                  if all(c["family"] is None and c["p"] == q for c, q in zip(self.calls[i:i + k], ps))]
        if len(starts) != 1:
            fail(f"a Holm correction of {k} p-values matches {len(starts)} runs of recorded comparisons, not one")
        fam = {"bench": self.bench_of(loc), "model": self.model_of(loc), "rows": self.calls[starts[0]:starts[0] + k],
               "holm_sign": list(out)}
        for c in fam["rows"]:
            c["family"] = fam
        self.families.append(fam)
        return out


class Capture(io.StringIO):
    def __init__(self, store, path):
        super().__init__(newline="")
        self.store, self.path = store, str(Path(path).resolve())

    def close(self):
        self.store[self.path] = self.getvalue().encode("utf-8")
        super().close()


@contextlib.contextmanager
def no_writes(store, modules):
    """Path.write_text and open(..., "w") of the given modules write into store; Path.mkdir does nothing."""
    wt, mk = pathlib.Path.write_text, pathlib.Path.mkdir

    def write_text(self, data, encoding=None, errors=None, newline=None):
        store[str(self.resolve())] = data.encode(encoding or "utf-8")
        return len(data)

    def opener(file, mode="r", *args, **kwargs):
        if any(c in mode for c in "wax+"):
            return Capture(store, file)
        return builtins.open(file, mode, *args, **kwargs)

    pathlib.Path.write_text, pathlib.Path.mkdir = write_text, lambda self, *a, **k: None
    for m in modules:
        m.open = opener
    try:
        yield
    finally:
        pathlib.Path.write_text, pathlib.Path.mkdir = wt, mk
        for m in modules:
            del m.open


# ---------------------------------------------------------------- the reports

def benchmarks_1_2(store):
    folder = ROOT / "benchmark-1-2"
    run = load("run_b12", folder / "run.py")
    names = {"benchmark_1": "Benchmark 1", "benchmark_2": "Benchmark 2"}
    rec = Recorder(run, lambda loc: names[loc["bench"]], lambda loc: loc["m"])
    cfg = run.load_config()
    groups, fields = run.load_fields()
    pr = json.loads(run.PROGRESS.read_text(encoding="utf-8"))
    run_dir = folder / pr["run"]
    with no_writes(store, [run]):
        run.write_resume(cfg, pr, run_dir, run.load_samples(cfg), groups, fields)
    files = [run_dir / b / "resume" / f"{m['id']}.md" for b in names for m in pr["models"]]
    files += [run_dir / b / "resume" / "metrics.csv" for b in names]
    return rec, files


def benchmark_with(script, name, store):
    mod = load(script.stem, script)
    rec = Recorder(mod.run, lambda loc: name, lambda loc: loc["m"])
    cfg = mod.load_config()
    groups, fields = mod.load_fields()
    pr = json.loads(mod.run.PROGRESS.read_text(encoding="utf-8"))
    run_dir = mod.HERE / pr["run"]
    with no_writes(store, [mod, mod.run]):
        mod.write_report(cfg, pr, run_dir, mod.run.load_samples(cfg), groups, fields)
    files = [run_dir / "report" / f"{m['id']}.md" for m in pr["models"]] + [run_dir / "report" / "metrics.csv"]
    return rec, files


def replica(store):
    rv = load("run_val_rules", ROOT / "benchmark-4-val" / "run_val_rules.py")
    rec = Recorder(rv.run, lambda loc: "Benchmark 4, validation replica", lambda loc: rv.MODEL)
    files = []
    with no_writes(store, [rv, rv.run]), contextlib.redirect_stdout(io.StringIO()):
        for m in rv.MODELS:
            rv.report(m)
            files.append(rv.OUT / "report.md")
    return rec, files


# ---------------------------------------------------------------- the permutation test

def permutation_p(d):
    """Two-sided p of the paired permutation test on the mean: every sign kept or changed with probability 1/2,
    N_PERM times, generator started again with SEED; p = (1 + permutations with |S*| >= |S|) / (N_PERM + 1)."""
    rnd = random.Random(SEED)
    target = abs(sum(d)) - TIE
    hits = 0
    for _ in range(N_PERM):
        t = 0.0
        for x in d:
            t += x if rnd.random() < 0.5 else -x
        if abs(t) >= target:
            hits += 1
    return (1 + hits) / (N_PERM + 1)


def f3(x):
    return "n/a" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.3f}"


def main():
    before = snapshot()
    store = {}
    recs, files = [], []
    for rec, fs in (benchmarks_1_2(store),
                    benchmark_with(ROOT / "benchmark-3" / "run_v4.py", "Benchmark 3", store),
                    benchmark_with(ROOT / "benchmark-4" / "run_rules.py", "Benchmark 4", store),
                    replica(store)):
        recs.append(rec)
        files += fs

    # controls
    for p in files:
        key = str(p.resolve())
        if key not in store:
            fail(f"{p} was not rebuilt")
        saved = p.read_bytes()
        if p.parent.parent.parent.name == "benchmark-4-val":
            # the saved reports of the replica name benchmark 4 by its folder in the working project, rules-graph/;
            # the script of this copy names it benchmark-4/ (benchmark-4-val/README.md, bench.py declared_change)
            saved = saved.replace(b"rules-graph/", b"benchmark-4/")
        if store[key] != saved:
            fail(f"{p}: the rebuilt report differs from the saved one")
    families = [f for r in recs for f in r.families]
    for f in families:
        if len(f["rows"]) != SIZES[f["bench"]]:
            fail(f"{f['bench']}, {f['model']}: family of {len(f['rows'])} comparisons, the paper says {SIZES[f['bench']]}")
        if f["holm_sign"] != recs[0]._holm([c["p"] for c in f["rows"]]):
            fail(f"{f['bench']}, {f['model']}: Holm computed again differs from the report")
        for c in f["rows"]:
            if c["used"] is not None and c["used"] != len(c["d"]):
                fail(f"{f['bench']}, {f['model']}, {c['label']}: {c['used']} reports but {len(c['d'])} differences")
    if snapshot() != before:
        fail("a file of the benchmark folders changed")

    L = ["# Permutation test beside the sign test",
         "",
         "Protocol in README.md. Differences recorded while the code of every benchmark rebuilt its saved reports.",
         f"Permutations: {N_PERM:,} sign flips per comparison, random.Random({SEED}) started again for every comparison; "
         f"two-sided p = (1 + permutations with |sum| >= observed |sum|) / {N_PERM + 1:,}. Holm in every family, "
         "separately for the two tests.",
         "",
         "## Controls",
         "",
         f"- Reports rebuilt in memory and byte-identical to the saved ones: {len(files)} of {len(files)} (the two of "
         "benchmark-4-val/ after rules-graph/ is written benchmark-4/ in the saved ones).",
         "- Families found from the calls of Holm: " + "; ".join(
             f"{f['bench']} {f['model']} {len(f['rows'])}" for f in families) + ". Sizes as in the paper (§3.5).",
         "- Holm computed again on the recorded sign tests equals the p (Holm) of the reports: yes.",
         "- Number of reports equal to the number of differences in every comparison: yes.",
         f"- Files of the four benchmark folders unchanged (md5 before and after): {len(before)} files.",
         ""]
    changed = []
    for f in families:
        perm = [permutation_p(c["d"]) for c in f["rows"]]
        holm_perm = recs[0]._holm(perm)
        L += [f"## {f['bench']}, {f['model']}", "",
              "| Comparison | Reports | Mean difference | 95% CI | p (signs) | p (permutation) | p Holm (signs) | "
              "p Holm (permutation) |", "|---|---|---|---|---|---|---|---|"]
        for c, pp, hs, hp in zip(f["rows"], perm, f["holm_sign"], holm_perm):
            pair = f"{c['a']} vs {c['b']}" if c["a"] else "single vs rules"
            name = f"{c['label']} ({pair})"
            mean = sum(c["d"]) / len(c["d"]) if c["d"] else float("nan")
            L.append(f"| {name} | {len(c['d'])} | {f3(mean)} | [{f3(c['lo'])}, {f3(c['hi'])}] | {c['p']:.3g} | "
                     f"{pp:.3g} | {hs:.3g} | {hp:.3g} |")
            if (hs < 0.05) != (hp < 0.05):
                changed.append(f"{f['bench']}, {f['model']}: {name}: p Holm signs {hs:.3g}, permutation {hp:.3g}")
        L.append("")
    L += ["## Comparisons where only one of the two tests has p Holm below 0.05", ""]
    L += [f"- {x}" for x in changed] or ["- none"]
    print("\n".join(L))


if __name__ == "__main__":
    main()

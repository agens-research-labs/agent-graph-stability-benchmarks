"""Width of the range of the answers, as fixed in PROTOCOL.md (same folder). No model is called; the answers saved by
benchmark v4 and by the clef pilot are read and never modified.

Benchmark v4: the answers are read, normalized and compared with the functions of the benchmark (run.py, read-only,
through benchmark-3/run_v4.py). For every document, configuration and field, the 10 answers give 45 pairs; the mean
width is the mean distance over the pairs (main measure), the maximum width the largest one. The 13 comparisons of each
model follow the v4 report (without the joint entropy), with bootstrap, sign test and Holm over the 13; single against
split_fixed is apart, without correction, as benchmark-3/single_vs_fixed.py. The entropy is given beside the width;
before writing anything the script checks that it is the same as in the v4 report and in single_vs_fixed.txt, and
stops if it is not.

Clef pilot: Jensen-Shannon divergence (base 2) between the probabilities of two repetitions of a line.

Usage: python3 range_measure.py   (writes out.txt next to this script)
"""
import importlib.util
import csv
import itertools
import json
import math
import statistics
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
V4 = ROOT / "benchmark-3"
CLEF = ROOT / "classifier-pilot" / "results-clef" / "answers.jsonl"

spec = importlib.util.spec_from_file_location("run_v4", V4 / "run_v4.py")
v4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v4)
run = v4.run

DATE_FORMATS = ["%d %B %Y", "%d %b %Y", "%B %d %Y", "%d/%m/%Y", "%d/%m/%y", "%d.%m.%Y", "%d-%m-%Y", "%d %m %Y",
                "%Y-%m-%d"]


# ---------------------------------------------------------------- distances


def levenshtein(a, b):
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def text_distance(a, b):
    return levenshtein(a, b) / max(len(a), len(b))


def full_date(s):
    """The date, when the normalized answer is a full date that exists in one of the formats of the protocol."""
    for f in DATE_FORMATS:
        try:
            return datetime.strptime(s, f)
        except ValueError:
            pass
    return None


def distance(kind, a, b):
    """a and b: normalized values (run.value) of a short field, or raw texts of a long one."""
    if a == b:
        return 0.0
    if kind == "long_text":
        return 1 - run.rouge_l(a, b)
    if a == "" or b == "":
        return 1.0
    if kind == "date":
        da, db = full_date(a), full_date(b)
        if da and db:
            return min(1.0, abs((da - db).days) / 365)
        return text_distance(a, b)
    if kind == "amount":
        x, y = float(a), float(b)
        return min(1.0, abs(x - y) / max(abs(x), abs(y)))
    if kind == "list":
        sa, sb = set(a.split(" | ")), set(b.split(" | "))
        return 1 - len(sa & sb) / len(sa | sb)
    return text_distance(a, b)


def widths(kind, values):
    """Mean and maximum distance over the pairs of the 10 answers."""
    d = [distance(kind, a, b) for a, b in itertools.combinations(values, 2)]
    return sum(d) / len(d), max(d)


# ---------------------------------------------------------------- benchmark v4


def compare(label, used, fa, fb):
    """As run_v4.write_report: fa, fb give the value of a document in the two configurations."""
    xa = [fa(s) for s in used]
    xb = [fb(s) for s in used]
    d = [p - q for p, q in zip(xa, xb)]
    lo, hi = run.bootstrap(d)
    return {"label": label, "n": len(used), "a": run.mean(xa), "b": run.mean(xb), "d": run.mean(d), "lo": lo,
            "hi": hi, "more": sum(v > 1e-12 for v in d), "less": sum(v < -1e-12 for v in d), "p": run.sign_test(d)}


def fmt(c):
    return (f"{run.f3(c['a'])} | {run.f3(c['b'])} | {run.f3(c['d'])} | [{run.f3(c['lo'])}, {run.f3(c['hi'])}] | "
            f"{c['more']}/{c['less']} | {c['p']:.3g}")


def report_rows():
    """The v4 report, metrics.csv: (model, measure) -> row."""
    run_dir = V4 / json.loads((V4 / "progress.json").read_text(encoding="utf-8"))["run"]
    with open(run_dir / "report" / "metrics.csv", newline="", encoding="utf-8") as f:
        return run_dir, {(r["model"], r["measure"], r["config_b"]): r for r in csv.DictReader(f)}


def same_as_report(c, r):
    return (str(c["n"]) == r["samples"] and run.f3(c["a"]) == r["mean_a"] and run.f3(c["b"]) == r["mean_b"]
            and run.f3(c["d"]) == r["difference"] and run.f3(c["lo"]) == r["ci_low"]
            and run.f3(c["hi"]) == r["ci_high"] and str(c["more"]) == r["samples_b_more_stable"]
            and str(c["less"]) == r["samples_b_less_stable"] and f"{c['p']:.3g}" == r["p_signs"])


def fixed_rows():
    """benchmark-3/single_vs_fixed.txt: model -> the cells of its row."""
    out = {}
    for line in (V4 / "single_vs_fixed.txt").read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells and cells[0] in v4.MODELS:
            out[cells[0]] = cells
    return out


def benchmark(out):
    cfg = v4.load_config()
    groups, fields = v4.load_fields()
    samples = run.load_samples(cfg)
    run_dir, rep = report_rows()
    fixed = fixed_rows()
    R = cfg["repetitions"]
    short = [f for f in fields if f["type"] != "long_text"]
    long = [f for f in fields if f["type"] == "long_text"]
    errors = []
    out += [f"## Benchmark v4\n", f"Answers: {run_dir.relative_to(ROOT)}", ""]
    for m in v4.MODELS:
        st, processed, fails = run.state_of(m, run_dir, samples, cfg, groups)
        ans = defaultdict(dict)
        for config in run.CONFIGS:
            for (x, r), rec in run.read_answers(run_dir, m, config, processed).items():
                ans[(x, config)][r] = rec["answers"]
        used = [x["id"] for x in samples if all(len(ans.get((x["id"], c), {})) == R for c in run.CONFIGS)]
        left = [x["id"] for x in samples if x["id"] not in used]

        cache = {}

        def per_field(x, config, f):
            """(mean width, maximum width, entropy) of a field in a document and configuration."""
            key = (x, config, f["id"])
            if key not in cache:
                node = "single" if config == "single" else f["group"]
                recs = [a[node][f["id"]] for _, a in sorted(ans[(x, config)].items())]
                if f["type"] == "long_text":
                    cache[key] = widths("long_text", recs) + (float("nan"),)
                else:
                    vals = [run.value(f, v) for v in recs]
                    cache[key] = widths(f["type"], vals) + (run.entropy(vals),)
            return cache[key]

        def measure(fs, config, i):
            return lambda x: run.mean([per_field(x, config, f)[i] for f in fs])

        plan = [("The 26 short fields", short, "single", "split", "Mean entropy of the 26 short fields")]
        for gr in groups:
            ids = [f for f in short if f["group"] == gr]
            plan.append((f"Group {gr} ({len(ids)} fields)", ids, "single", "split",
                         f"Group {gr}: mean entropy of its {len(ids)} fields"))
        for f in long:
            plan.append((f"{f['id']} (long text)", [f], "single", "split", f"{f['id']}: text dispersion (1 - ROUGE-L)"))
        for gr in groups:
            plan.append((f"Agent {gr}", [f for f in short if f["group"] == gr], "split", "split_fixed", gr))

        rows = []
        for label, fs, a, b, rlabel in plan:
            w = compare(label, used, measure(fs, a, 0), measure(fs, b, 0))
            mx = (run.mean([measure(fs, a, 1)(x) for x in used]), run.mean([measure(fs, b, 1)(x) for x in used]))
            is_long = fs[0]["type"] == "long_text"
            # the check: entropy (short fields) or text dispersion = mean width (long texts) as in the v4 report
            e = w if is_long else compare(label, used, measure(fs, a, 2), measure(fs, b, 2))
            if not same_as_report(e, rep[(m, rlabel, b)]):
                errors.append(f"{m}, {label}: not the same as the v4 report")
            rows.append((label, a, b, w, mx, None if is_long else e))
        for r, ph in zip(rows, run.holm([r[3]["p"] for r in rows])):
            r[3]["holm"] = ph

        sf = compare("single against split_fixed", used, measure(short, "single", 0), measure(short, "split_fixed", 0))
        sfe = compare("", used, measure(short, "single", 2), measure(short, "split_fixed", 2))
        sfm = (run.mean([measure(short, "single", 1)(x) for x in used]),
               run.mean([measure(short, "split_fixed", 1)(x) for x in used]))
        cells = fixed.get(m, [])
        if cells[1:8] != [str(sfe["n"]), run.f3(sfe["a"]), run.f3(sfe["b"]), run.f3(sfe["d"]),
                          f"[{run.f3(sfe['lo'])}, {run.f3(sfe['hi'])}]", f"{sfe['more']}/{sfe['less']}",
                          f"{sfe['p']:.3g}"]:
            errors.append(f"{m}, single against split_fixed: not the same as single_vs_fixed.txt")

        out += [f"### {m}\n",
                f"Documents: {len(used)}, complete in all three configurations"
                + (f"; left out: {', '.join(x[:8] for x in left)}" if left else "") + ".", "",
                "Mean width (A, B, difference A minus B: positive when B is narrower), 95% interval, documents narrower "
                "/ wider in B, p of the sign test, p corrected with Holm over the 13 comparisons. Then the maximum "
                "width (mean over the documents, no test) and the entropy of the v4 report (long texts: their mean "
                "width is the text dispersion of the report).", "",
                "| Comparison | A | B | Documents | Width A | Width B | Difference | 95% CI | Narrower / wider in B | "
                "p (signs) | p (Holm) | Max width A | Max width B | Entropy A | Entropy B | Entropy difference |",
                "|" + "---|" * 16]
        for label, a, b, w, mx, e in rows:
            ent = "— | — | —" if e is None else f"{run.f3(e['a'])} | {run.f3(e['b'])} | {run.f3(e['d'])}"
            out.append(f"| {label} | {a} | {b} | {w['n']} | {fmt(w)} | {w['holm']:.3g} | {run.f3(mx[0])} | "
                       f"{run.f3(mx[1])} | {ent} |")
        out += ["", "Apart, not corrected (as single_vs_fixed.py): the 26 short fields, single against split_fixed.", "",
                "| A | B | Documents | Width A | Width B | Difference | 95% CI | Narrower / wider in B | p (signs) | "
                "Max width A | Max width B | Entropy A | Entropy B | Entropy difference |", "|" + "---|" * 14,
                f"| single | split_fixed | {sf['n']} | {fmt(sf)} | {run.f3(sfm[0])} | {run.f3(sfm[1])} | "
                f"{run.f3(sfe['a'])} | {run.f3(sfe['b'])} | {run.f3(sfe['d'])} |", ""]
    return errors


# ---------------------------------------------------------------- clef pilot


def js(p, q):
    keys = sorted(set(p) | set(q))
    sp, sq = sum(p.values()), sum(q.values())
    p = [p.get(k, 0) / sp for k in keys]
    q = [q.get(k, 0) / sq for k in keys]
    m = [(x + y) / 2 for x, y in zip(p, q)]
    kl = lambda a: sum(x * math.log2(x / y) for x, y in zip(a, m) if x > 0)
    return (kl(p) + kl(q)) / 2


def p90(xs):
    xs = sorted(xs)
    return xs[math.ceil(0.9 * len(xs)) - 1]


def clef(out):
    by = defaultdict(dict)
    for line in CLEF.read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        by[(r["doc"], r["n"])][r["rep"]] = r
    lines = {k: v for k, v in by.items() if len(v) == 3}
    groups = {"chosen section changes": [], "chosen section the same": []}
    for v in lines.values():
        reps = [v[i] for i in sorted(v)]
        d = [js(a["probabilities"], b["probabilities"]) for a, b in itertools.combinations(reps, 2)]
        key = "chosen section changes" if len({r["choice"] for r in reps}) > 1 else "chosen section the same"
        groups[key].append((sum(d) / len(d), max(d)))
    out += ["## Clef pilot\n", f"Answers: {CLEF.relative_to(ROOT)}. Lines with all 3 repetitions: {len(lines)} of "
            f"{len(by)}. Jensen-Shannon divergence (base 2) between two repetitions of a line; per line the mean and "
            "the maximum over the 3 pairs.", "",
            "| Lines | Number | Mean: median | Mean: 90th percentile | Mean: maximum | Max: median | "
            "Max: 90th percentile | Max: maximum |", "|---|---|---|---|---|---|---|---|"]
    for k, v in groups.items():
        mean_, max_ = [x[0] for x in v], [x[1] for x in v]
        out.append(f"| {k} | {len(v)} | {statistics.median(mean_):.4f} | {p90(mean_):.4f} | {max(mean_):.4f} | "
                   f"{statistics.median(max_):.4f} | {p90(max_):.4f} | {max(max_):.4f} |")
    out.append("")


def main():
    out = ["# Width of the range of the answers\n", "Protocol: PROTOCOL.md. Distances from 0 (same answer) to 1.\n"]
    errors = benchmark(out)
    if errors:
        sys.exit("Stopped, nothing written:\n" + "\n".join(errors))
    clef(out)
    text = "\n".join(out) + "\n"
    (HERE / "out.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()

"""The 21 calls of split with gpt-oss in the diagnostic run at log level debug (results/v4-debug/), one per line.

For each call: the report (found by the text of the first five numbered lines of the prompt, letters and digits only) and its length in characters,
duration, kind of answer, start of the reasoning. Kinds of answer:
- empty object: the answer is {};
- all empty: a JSON object whose fields are all empty lists;
- some empty: a JSON object with at least one field not empty, and how many of its fields are empty;
- not JSON: the answer cannot be read as JSON (for example cut at max_tokens).
Then the counts, also for the calls shorter than 3 seconds. Model-free, read-only.

Run from this folder: python3 debug_calls.py > debug_calls_out.txt
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOG = HERE / "results" / "v4-debug" / "gpt-oss-20b-cloud" / "split.log"
CSV = HERE.parent / "benchmark-1-2" / "data" / "test.csv"


def reports():
    csv.field_size_limit(10 ** 9)
    with open(CSV, encoding="utf-8", newline="") as f:
        return {r["document_path"].rsplit("/", 1)[-1].split(".")[0]: r["text"] for r in csv.DictReader(f)}


def squeeze(s):
    """Letters and digits only, lower case: the prompt holds the text after the utility clean, the CSV before it."""
    return re.sub(r"[\W_]+", "", s).lower()


def report_of(prompt, texts):
    """The report whose text holds the first five numbered lines of the prompt ("[1] ..."), if exactly one does."""
    lines = [l.split("] ", 1)[1] for l in prompt.splitlines() if l[:3] in ("[1]", "[2]", "[3]", "[4]", "[5]")]
    if not lines:
        return "?"
    first = squeeze("".join(lines))
    hit = [k for k, t in texts.items() if first and first in squeeze(t)]
    return hit[0] if len(hit) == 1 else "?"


def kind(answer):
    try:
        a = json.loads(answer)
    except (TypeError, ValueError):
        return "not JSON", None
    if not isinstance(a, dict):
        return "not JSON", None
    if not a:
        return "empty object", None
    empty = sum(1 for v in a.values() if not v)
    if empty == len(a):
        return "all empty", f"{empty}/{len(a)}"
    return "some empty", f"{empty}/{len(a)}"


texts = reports()
calls = []
for line in LOG.read_text(encoding="utf-8").splitlines():
    if '"model.call"' not in line:
        continue
    d = json.loads(line)
    k, n = kind(d.get("answer"))
    rep = report_of(d.get("prompt") or "", texts)
    calls.append((float(d["duration"]), k, n, (d.get("reasoning") or "").replace("\n", " "), rep))

print(f"calls: {len(calls)}\n")
print("| # | Report | Characters | Seconds | Answer | Empty fields | Reasoning (first 90 characters) |")
print("|---|---|---|---|---|---|---|")
for i, (s, k, n, r, rep) in enumerate(calls, 1):
    size = len(texts[rep]) if rep in texts else ""
    print(f"| {i} | {rep[:8]} | {size} | {s:.1f} | {k} | {n or ''} | {r[:90]} |")
print()
print("all calls:", dict(Counter(k for _, k, _, _, _ in calls)))
print("calls under 3 seconds:", sum(1 for s, *_ in calls if s < 3),
      dict(Counter(k for s, k, _, _, _ in calls if s < 3)))
print("empty objects by report:", dict(Counter(rep[:8] for _, k, _, _, rep in calls if k == "empty object")))

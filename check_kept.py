"""Is the published code the code that produced the results?

Every run of the benchmarks kept, at its start, a copy of its code, configuration, graphs and utilities in
results/<run>/kept/. After the runs, for publication, three folders were renamed to the names of the paper:

    realkie-containment  ->  benchmark-1-2   (benchmarks 1 and 2)
    benchmark-v4         ->  benchmark-3
    rules-graph          ->  benchmark-4

and the old names were replaced by the new ones in the code, the graphs and the READMEs (never in the saved results).
This script compares every kept file with the published one: first byte for byte, then after applying the same
renaming and the exact YAML description corrections documented in docs/provenance.md.
Run from this folder with python3 check_kept.py.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RENAMED = {"realkie-containment": "benchmark-1-2", "benchmark-v4": "benchmark-3", "rules-graph": "benchmark-4"}
# kept/ of benchmarks 1 and 2 holds paths relative to their own folder; the others, relative to the parent folder
RUNS = (
    ("benchmarks 1 and 2", ROOT / "benchmark-1-2/results/run_2026-11-25_13-50-47/kept", ROOT / "benchmark-1-2"),
    ("benchmark 3", ROOT / "benchmark-3/results/run_2026-12-01_12-17-56/kept", ROOT),
    ("benchmark 4", ROOT / "benchmark-4/results/run_2026-12-04_14-18-03/kept", ROOT),
    # added 5 December 2026; run_multi.py also differs in two lines that read the kept graph of benchmark 3 under its
    # old folder name (see multi-input-test/README.md), so it is listed as different
    ("multi-input test", ROOT / "multi-input-test/results/haiku-5.5-cloud/kept", ROOT),
    # added 7 December 2026: the runs of that day kept run_multi.py as it was when each started, before options added
    # later in the day (see multi-input-test/README.md, "Published copy"), so it is listed as different
    ("multi-input test, random order", ROOT / "multi-input-test/results/haiku-5.5-cloud-random/kept", ROOT),
    ("multi-input test, gemma", ROOT / "multi-input-test/results/gemma4-31b-cloud-random/kept", ROOT),
    ("multi-input test, finances", ROOT / "multi-input-test/results/haiku-5.5-cloud-finances-random/kept", ROOT),
    # added 10 December 2026: run_val_rules.py differs in three lines that read kept files under their old folder names
    # and in the header of the report, which said "gemma" for both models (see benchmark-4-val/README.md), so it is
    # listed as different; its kept copy holds the script alone, relative to its own folder
    ("benchmark 4 on val, gemma", ROOT / "benchmark-4-val/results/gemma4-31b-cloud/kept", ROOT / "benchmark-4-val"),
    ("benchmark 4 on val, Haiku", ROOT / "benchmark-4-val/results/haiku-5.5-cloud/kept", ROOT / "benchmark-4-val"),
)


import sys
sys.path.insert(0, str(ROOT / "benchmark-4"))
from published_metadata import published


def normalized(kept_file, live):
    text = kept_file.read_text(encoding="utf-8")
    for a, b in RENAMED.items():
        text = text.replace(a, b)
    return published(text, live) if live.is_relative_to(ROOT / "benchmark-4") else text


for name, kept, base in RUNS:
    same, after, other = [], [], []
    for p in sorted(kept.rglob("*")):
        if not p.is_file() or p.name == "a-graph-version.txt":
            continue
        rel = p.relative_to(kept).parts
        live = base.joinpath(RENAMED.get(rel[0], rel[0]), *rel[1:])
        shown = str(live.relative_to(ROOT))
        if live.exists() and p.read_bytes() == live.read_bytes():
            same.append(shown)
        elif live.exists() and normalized(p, live) == live.read_text(encoding="utf-8"):
            after.append(shown)
        else:
            other.append(shown)
    print(f"== {name}: {kept.relative_to(ROOT)} ({(kept / 'a-graph-version.txt').read_text().strip()})")
    print(f"   identical byte for byte: {len(same)}")
    print(f"   identical after documented path and description edits: {len(after)}")
    for f in after:
        print(f"      {f}")
    print(f"   different or missing: {len(other)}")
    for f in other:
        print(f"      {f}")

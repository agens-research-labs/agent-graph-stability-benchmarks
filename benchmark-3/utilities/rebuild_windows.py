#!/usr/bin/env python3
"""Output utility of split in benchmark v4: turns the line numbers of the answer into the five sections of the agents.

Arguments: the path of fields.yml and the path of the windows of the model (windows/<model>.json, written by
run_v4.py). Receives {"text": "<answer>"}, the JSON object of split with one list of line numbers for each of the 28
fields, and reads the lines of the report from the file that number_lines.py (split-graph-test) saved for this run of
a-graph, then deletes it.

For every field, each line number given by split becomes the lines from n - k to n + k, where k is the window of the
field for the model (lines above and below the value, from the minimal context of context-test/report-2.md; 0 for the
two long texts). The text of a group is made of the lines of all its fields, in the order of the report, each line
once; a number that is not a line of the report is left out. This is rebuild_sections.py of split-graph-test with the
windows added: with every window 0 it gives the same text.

Answers {"text": "<JSON object>"} with one text for each group of fields.yml and "numbers", the answer of split as it
was, for the measures: section.py gives each agent only its own sections, so the agents do not see it.
"""
import json
import os
import sys
import tempfile
from pathlib import Path

import yaml

FOLDER = Path(tempfile.gettempdir()) / "a-graph-doc"


def sections(answer, lines, groups, windows):
    out = {}
    for gr, fields in groups.items():
        numbers = set()
        for f in fields:
            k = windows[f["id"]]
            for n in answer.get(f["id"], []):
                if isinstance(n, int) and not isinstance(n, bool) and 1 <= n <= len(lines):
                    numbers.update(range(max(1, n - k), min(len(lines), n + k) + 1))
        out[gr] = "\n".join(lines[n - 1] for n in sorted(numbers))
    return out


def main():
    groups = yaml.safe_load(Path(sys.argv[1]).read_text(encoding="utf-8"))["groups"]
    windows = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))["windows"]
    answer = json.loads(json.load(sys.stdin)["text"])
    path = FOLDER / f"split-{os.getsid(0)}.json"
    lines = json.loads(path.read_text(encoding="utf-8"))
    out = sections(answer, lines, groups, windows)
    out["numbers"] = answer
    path.unlink()
    json.dump({"text": json.dumps(out, ensure_ascii=False)}, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()

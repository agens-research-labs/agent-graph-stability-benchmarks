#!/usr/bin/env python3
"""Output utility of split: turns the line numbers of the answer into the five sections of benchmark 2.

Argument: the path of fields.yml. Receives {"text": "<answer>"}, the JSON object of split with one list of line numbers
for each of the 28 fields, and reads the lines of the report from the file that number_lines.py saved for this run of
a-graph, then deletes it. Answers {"text": "<JSON object>"} with one text for each group of fields.yml, made of the
lines of its fields in the order of the report, each line once, as in the test v4 of split; a number that is not a
line of the report is left out. The object also holds "numbers", the answer of split as it was, for the measures:
section.py gives each agent only its own sections, so the agents do not see it.
"""
import json
import os
import sys
import tempfile
from pathlib import Path

import yaml

FOLDER = Path(tempfile.gettempdir()) / "a-graph-doc"


def main():
    groups = yaml.safe_load(Path(sys.argv[1]).read_text(encoding="utf-8"))["groups"]
    answer = json.loads(json.load(sys.stdin)["text"])
    path = FOLDER / f"split-{os.getsid(0)}.json"
    lines = json.loads(path.read_text(encoding="utf-8"))
    out = {}
    for gr, fields in groups.items():
        numbers = {n for f in fields for n in answer.get(f["id"], [])
                   if isinstance(n, int) and not isinstance(n, bool) and 1 <= n <= len(lines)}
        out[gr] = "\n".join(lines[n - 1] for n in sorted(numbers))
    out["numbers"] = answer
    path.unlink()
    json.dump({"text": json.dumps(out, ensure_ascii=False)}, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()

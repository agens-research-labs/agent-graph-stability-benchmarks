#!/usr/bin/env python3
"""Input utility of split: numbers the lines of the report and saves them in a file of this run of a-graph.

Receives {"text": "<report>"} (after clean.py) and answers {"text": "<report with numbered lines>"}: the empty lines
are left out, and each of the others begins with its number in square brackets, as in the test v4 of split. The lines
are saved in <temp>/a-graph-doc/split-<session>.json, where <session> is the session of the process: every run of
a-graph is started by run.py in a session of its own, and the programs a-graph starts are in the same session, so
runs at the same time use different files (verified in session-file-test).
"""
import json
import os
import sys
import tempfile
from pathlib import Path

FOLDER = Path(tempfile.gettempdir()) / "a-graph-doc"


def main():
    text = json.load(sys.stdin)["text"]
    lines = [line for line in text.splitlines() if line.strip()]
    FOLDER.mkdir(exist_ok=True)
    path = FOLDER / f"split-{os.getsid(0)}.json"
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(lines, ensure_ascii=False), encoding="utf-8")
    tmp.replace(path)
    json.dump({"text": "\n".join(f"[{i}] {line}" for i, line in enumerate(lines, 1))}, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()

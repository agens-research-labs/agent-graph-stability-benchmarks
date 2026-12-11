#!/usr/bin/env python3
"""Input utility of the context test: builds the text the agent receives for one condition, and saves the labelled
values the answer will be scored against.

Arguments: the path of data/test.csv. Receives {"text": "<condition>"}, a JSON object written by test_context.py:
  sample     the id of the report (the name of the file of document_path);
  group      the group of the agent;
  identity   true for the groups whose agent also receives the section identity (people, finances);
  k          the lines above and below the value, or null for the whole report;
  span       [first, last]: the non-empty lines of the value, counted from 0 (ignored for the whole report);
  control    optional; true for the negative control: the window without the lines of the value;
  targets    the fields scored, each {"id", "type", "label"}: the labelled value of the occurrence used.
Answers {"text": "<the parts of the report>"} in the form section.py gives to the sections of split: the text alone,
or for people and finances the text under the name of the group and the section identity written as (nothing). The
utility clean.py follows it in the graph. The targets are saved in <temp>/a-graph-doc/context-<session>.json, where
<session> is the session of the process (the method verified in session-file-test).
"""
import csv
import json
import os
import sys
import tempfile
from pathlib import Path

FOLDER = Path(tempfile.gettempdir()) / "a-graph-doc"


def report(path, sample):
    csv.field_size_limit(10 ** 9)
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if Path(r["document_path"]).stem == sample:
                return r["text"]
    sys.exit(f"window.py: the report {sample} is not in {path}")


def main():
    cond = json.loads(json.load(sys.stdin)["text"])
    text = report(sys.argv[1], cond["sample"])
    if cond["k"] is None:
        part = text
    else:
        lines = [x for x in text.split("\n") if x.strip()]
        first, last = cond["span"]
        keep = range(max(0, first - cond["k"]), min(len(lines), last + cond["k"] + 1))
        part = "\n".join(lines[i] for i in keep if not (cond.get("control") and first <= i <= last))
    if cond["identity"]:
        part = f"{cond['group'].upper()}:\n{part}\n\nIDENTITY:\n(nothing)"
    FOLDER.mkdir(exist_ok=True)
    path = FOLDER / f"context-{os.getsid(0)}.json"
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(cond["targets"], ensure_ascii=False), encoding="utf-8")
    tmp.replace(path)
    json.dump({"text": part}, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()

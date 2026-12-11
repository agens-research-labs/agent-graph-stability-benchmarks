#!/usr/bin/env python3
"""a-graph utility (stdio): receives {"text": <JSON of the split node>} and returns {"text": ...} with only the sections
named in the arguments, in the order given. With one section it returns its text; with more sections, each one
preceded by its name. An empty section becomes "(nothing)". If the JSON is not valid or a key is missing, it exits with
an error and the run stops: better a visible error than an agent working on a wrong text."""
import json
import sys

keys = sys.argv[1:]
if not keys:
    sys.exit("section.py: give at least one section")
try:
    received = json.loads(sys.stdin.read())
    data = json.loads(received["text"])
except (json.JSONDecodeError, KeyError, TypeError) as e:
    sys.exit(f"section.py: input not valid ({e})")
if not isinstance(data, dict):
    sys.exit("section.py: the output of the split node is not a JSON object")
missing = [k for k in keys if k not in data]
if missing:
    sys.exit(f"section.py: the sections {missing} are missing; present {sorted(data)}")
parts = []
for k in keys:
    text = data[k].strip() if isinstance(data[k], str) else ""
    text = text or "(nothing)"
    parts.append(text if len(keys) == 1 else f"{k.upper()}:\n{text}")
json.dump({"text": "\n\n".join(parts)}, sys.stdout, ensure_ascii=False)

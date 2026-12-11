#!/usr/bin/env python3
"""a-graph utility (stdio): receives {"text": <the answers of the branches of a group>}, which a-graph packs as one JSON
list of {"from_node": <id>, "content": <answer>}, and returns {"text": <one JSON record>} with all the fields of all the
answers, in the order of the branches. No value is changed. Two answers with the same field, or an answer that is not a
JSON object, stop the run: better a visible error than a record put together wrong."""
import json
import sys

try:
    received = json.loads(sys.stdin.read())
    answers = json.loads(received["text"])
except (json.JSONDecodeError, KeyError, TypeError) as e:
    sys.exit(f"aggregate.py: input not valid ({e})")
if not isinstance(answers, list):
    sys.exit("aggregate.py: the input is not the list of the answers of the branches")
record = {}
for a in answers:
    content = a.get("content") if isinstance(a, dict) else None
    if isinstance(content, str):
        try:
            content = json.loads(content)
        except json.JSONDecodeError:
            pass
    if not isinstance(content, dict):
        sys.exit(f"aggregate.py: the answer of {a.get('from_node') if isinstance(a, dict) else a!r} is not a JSON object")
    for k, v in content.items():
        if k in record:
            sys.exit(f"aggregate.py: the field {k} is in more than one answer")
        record[k] = v
json.dump({"text": json.dumps(record, ensure_ascii=False)}, sys.stdout, ensure_ascii=False)

#!/usr/bin/env python3
"""A fake a-graph, to check run_val_rules.py without calling any model (10 December 2026).

--check and --version go to the real a-graph. Every other call reads the graph and, for every node that reads the
report, runs its input utilities in order (clean, then the rule of the agent) with the files the graph names, in the
folder where it is started, as a-graph does: so the paths of the kept utilities are those of the real run. In place of
the model every node answers with random values of its schema, and validate answers valid. The log has a line
node.end with tokens for every node.
  2% of the runs: one field missing in one node (an attempt of the model); 0.5%: an error of the service (retried).
  FAKE_CREDIT=1: every call fails as a-graph failed when the credit of Anthropic ran out (exit 3, a 400, the message
  about the credit only in a JSON line of the log): run_val_rules.py must stop at the first one.
  FAKE_DOWN=1: every call is an error of the service: run_val_rules.py must stop after run.SERVICE_OUTAGE in a row.

Use through simulate.sh, which runs a copy of run_val_rules.py so that nothing goes into the real results/.
"""
import json
import os
import random
import subprocess
import sys
import time

import yaml

if len(sys.argv) > 1 and sys.argv[1] in ("--check", "--version"):
    os.execvp("a-graph", ["a-graph"] + sys.argv[1:])
graph = yaml.safe_load(open(sys.argv[1], encoding="utf-8"))
utilities = {u["id"]: u for u in graph.get("utilities", [])}
report = sys.stdin.read().rstrip("\n\r")


def utility(uid, text):
    u = utilities[uid]
    p = subprocess.run([u["command"], *u["args"]], input=json.dumps({"text": text}), capture_output=True, text=True,
                       timeout=u.get("timeout", 30))
    if p.returncode != 0:
        print(f"utility {uid}: {p.stderr}", file=sys.stderr)
        sys.exit(1)
    return json.loads(p.stdout)["text"]


if os.environ.get("FAKE_CREDIT"):
    print(json.dumps({"code": "model.error", "node": "x", "body": "Your credit balance is too low to access the "
                      "Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."}), file=sys.stderr)
    print("[execution] node(x) (model_failed): model `m` (anthropic): the provider answered 400 "
          "(invalid_request_error)", file=sys.stderr)
    sys.exit(3)
rnd = random.Random()
x = rnd.random()
if os.environ.get("FAKE_DOWN") or x < 0.005:
    print("[execution] node(x) (model_failed): model `m` (ollama): the provider answered 503", file=sys.stderr)
    sys.exit(3)
time.sleep(rnd.random() * 0.05)

items = []
for n in graph["graph"]["nodes"]:
    out = n["message"]["output"]
    schema = out.get("schema") or out.get("schema_prompt")
    if n["id"] == "validate":
        items.append({"node": "validate", "message": {"valid": True, "reasons": ""}})
    else:
        used = n["message"]["input"].get("utility", [])
        text = report
        for uid in ([used] if isinstance(used, str) else used):
            text = utility(uid, text)
        answer = {}
        for k, p in schema["properties"].items():
            if p["type"] == "array":
                answer[k] = rnd.sample(["a", "b", "c"], rnd.choice([0, 1, 2]))
            else:
                answer[k] = rnd.choice(["", "a", "b"])
        items.append({"node": n["id"], "message": answer})
    print(json.dumps({"code": "node.end", "node": n["id"], "input_tokens": 100, "output_tokens": 10, "stop": "End"}),
          file=sys.stderr)
if x < 0.025:
    del items[0]["message"][next(iter(items[0]["message"]))]
print(json.dumps({"items": items}))

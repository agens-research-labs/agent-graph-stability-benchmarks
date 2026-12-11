#!/usr/bin/env python3
"""A fake a-graph, to check run_val.py without calling any model (10 December 2026).

--check and --version go to the real a-graph. Every other call reads the graph, runs the input utilities of the node
split in order (clean, number) with the files the graph names, in the folder where it is started, as a-graph does;
answers in place of the model with random line numbers for the 28 fields (some outside the report); then runs the
output utility (rebuild) and gives its answer as the message of split. So the paths of the utilities, the file of the
session and the rebuilding are those of the real run.
  2% of the answers lack a field (an attempt of the model); 0.5% are errors of the service (retried).
  FAKE_MIX=1: the sections are changed after the rebuilding (the file of the session mixed up): run_val.py must stop.
  FAKE_CREDIT=1: every call fails as a-graph failed when the credit of Anthropic ran out (10 December 2026): exit 3,
  a 400, the message about the credit only in a JSON line of the log. run_val.py must stop at the first one.

Use through simulate.sh, which runs a copy of run_val.py so that nothing goes into the real results/.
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
utilities = {u["id"]: u for u in graph["utilities"]}
node = next(n for n in graph["graph"]["nodes"] if n["id"] == "split")
keys = node["message"]["output"].get("schema", node["message"]["output"].get("schema_prompt"))["required"]


def utility(uid, text):
    u = utilities[uid]
    p = subprocess.run([u["command"], *u["args"]], input=json.dumps({"text": text}), capture_output=True, text=True,
                       timeout=u.get("timeout", 30))
    if p.returncode != 0:
        print(f"utility {uid}: {p.stderr}", file=sys.stderr)
        sys.exit(1)
    return json.loads(p.stdout)["text"]


if os.environ.get("FAKE_CREDIT"):
    print(json.dumps({"code": "model.error", "node": "split", "body": "Your credit balance is too low to access the "
                      "Anthropic API. Please go to Plans & Billing to upgrade or purchase credits."}), file=sys.stderr)
    print("[execution] node(split) (model_failed): model `m` (anthropic): the provider answered 400 "
          "(invalid_request_error)", file=sys.stderr)
    sys.exit(3)
rnd = random.Random()
time.sleep(rnd.random() * 0.05)
x = rnd.random()
if x < 0.005:
    print("node split: the provider answered 529: overloaded", file=sys.stderr)
    sys.exit(1)
text = sys.stdin.read().rstrip("\n\r")
for uid in node["message"]["input"]["utility"]:
    text = utility(uid, text)
n = len(text.splitlines())
answer = {k: sorted(rnd.sample(range(1, n + 3), min(n + 2, rnd.choice([0, 1, 1, 2, 3])))) for k in keys}
if x < 0.025:
    del answer[keys[0]]
out = json.loads(utility(node["message"]["output"]["utility"], json.dumps(answer)))
if os.environ.get("FAKE_MIX"):
    out["identity"] += "\na line of another report"
print(json.dumps({"items": [{"node": "split", "message": out}]}))
print(json.dumps({"code": "node.end", "node": "split", "input_tokens": 100, "output_tokens": 10, "stop": "End"}),
      file=sys.stderr)

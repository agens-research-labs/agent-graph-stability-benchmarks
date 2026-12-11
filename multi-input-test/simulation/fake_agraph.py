#!/usr/bin/env python3
"""A fake a-graph, to check run_multi.py without calling any model (5 December 2026).

--check and --version go to the real a-graph. Every other call reads the message (the answer of split), builds the
sections people and identity as section.py does, and answers as the node people would, with no model:
  trustee_name       depends on the text (one of 3 values): the measure must find it;
  examination_date   depends on the text (one of 2 values): the same;
  trustee_title      random, the same distribution on every text: it must stay at the level of the shuffles;
  the other fields   always the same value.
2% of the answers are not valid (an attempt of the model) and 0.5% are errors of the service (retried).

Use, from a copy of the folder that contains benchmark-1-2/, benchmark-3/ and multi-input-test/ (links to the
first two are enough), so that the results of the simulation never go into the real results/:
    A_GRAPH=<path>/fake_agraph.py python3 run_multi.py
"""
import hashlib
import json
import os
import random
import sys
import time

if len(sys.argv) > 1 and sys.argv[1] in ("--check", "--version"):
    os.execvp("a-graph", ["a-graph"] + sys.argv[1:])
agent = "finances" if os.path.basename(sys.argv[1]).startswith("finances") else "people"   # added 7 December 2026
split = json.loads(sys.stdin.read())
text = "\n\n".join(f"{k.upper()}:\n{(split[k] or '').strip() or '(nothing)'}" for k in (agent, "identity"))
h = int(hashlib.md5(text.encode()).hexdigest(), 16)
rnd = random.Random()
time.sleep(0.01)
x = rnd.random()
if x < 0.005:
    print("the provider answered 529: overloaded", file=sys.stderr)
    sys.exit(1)
if x < 0.025:
    print(json.dumps({"items": [{"node": agent, "message": {"trustee_name": "not a list"}}]}))
    sys.exit(0)
if agent == "people":
    answer = {"trustee_name": [f"name {h % 3}"], "trustee_title": [rnd.choice(["chair", "chair", "treasurer"])],
              "independent_examiner_name": "J Smith", "independent_examiner_company": "",
              "examination_date": f"{h % 2} may 2018", "named_donor": [], "named_employee": []}
else:   # finances: two amounts depend on the text, one is random, the others fixed
    answer = {"cash_in_hand_current_year_end": f"{1000 + h % 3}", "cash_in_hand_previous_year_end": "900",
              "net_assets_current_year_end": f"{5000 + h % 2}", "net_assets_previous_year_end": "4000",
              "net_income_current_year_end": rnd.choice(["100", "100", "-100"]), "net_income_previous_year_end": ""}
print(json.dumps({"items": [{"node": agent, "message": answer}]}))
print(json.dumps({"code": "node.end", "node": agent, "input_tokens": 100, "output_tokens": 10, "stop": "End"}),
      file=sys.stderr)

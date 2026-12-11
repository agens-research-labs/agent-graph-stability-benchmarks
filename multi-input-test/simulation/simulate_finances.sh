#!/usr/bin/env bash
# The simulation of the run of the agent finances (7 December 2026), with the fake a-graph (no model called, no
# cost), on a copy in a temporary folder; the same steps as simulate_random.sh:
#   1. the report of the run of 5 December 2026 (people), rebuilt from a copy of its folder with the script of today,
#      must be identical to results/haiku-5.5-cloud/report-threshold.md (the option --agent changes nothing for people);
#   2. the run of finances with --random-order in a new folder, stopped with Ctrl+C after 20 seconds, a last line cut by hand;
#      a resume without --random-order must be refused; the resume with the same options goes to the end;
#   3. the count of the answers, and the order: the calls in the file follow the shuffled order, and the 10 calls on
#      one text are spread over the run;
#   4. the report rebuilt with --report-only identical; the new sections of the report printed.
# Run from this folder: bash simulate_finances.sh > simulate_finances_out.txt
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
T="$(mktemp -d)"
trap 'rm -rf "$T"' EXIT
ln -s "$ROOT/benchmark-1-2" "$T/benchmark-1-2"
ln -s "$ROOT/benchmark-3" "$T/benchmark-3"
mkdir -p "$T/multi-input-test/results"
cp "$ROOT/multi-input-test/run_multi.py" "$T/multi-input-test/"
cp -r "$ROOT/multi-input-test/results/haiku-5.5-cloud" "$T/multi-input-test/results/"
cd "$T/multi-input-test"
OLD=results/haiku-5.5-cloud
OUT=results/haiku-5.5-cloud-finances-random
OPTS="--agent finances --random-order --out haiku-5.5-cloud-finances-random"

echo "== 1. the report of 5 December rebuilt with the script of today"
python3 run_multi.py --report-only --report-name check.md > /dev/null
cmp -s $OLD/check.md "$ROOT/multi-input-test/$OLD/report-threshold.md" \
  && echo "identical to report-threshold.md" || echo "DIFFERENT from report-threshold.md"

export A_GRAPH="$HERE/fake_agraph.py"
echo "== 2. finances, random order: first start, stopped with Ctrl+C after 20 seconds"
timeout -s INT 20 python3 run_multi.py $OPTS > /dev/null || true
echo "answers after the stop: $(grep -c '' $OUT/answers.jsonl); order.txt: $(cat $OUT/order.txt)"
printf '{"sample": "cut' >> $OUT/answers.jsonl
echo "== resume without --random-order (must be refused)"
python3 run_multi.py --agent finances --out haiku-5.5-cloud-finances-random 2>&1 | tail -1 || true
echo "== resume with the same options, after a last line cut by hand"
python3 run_multi.py $OPTS | grep -E "incomplete|completed|not completed|stopped" | cut -c 21-

echo "== 3. answers and order"
python3 - <<'EOF'
import csv
import json
import random
from collections import Counter, defaultdict
out = "results/haiku-5.5-cloud-finances-random"
rows = [json.loads(l) for l in open(f"{out}/answers.jsonl")]
keys = [(r["sample"], r["ctx"], r["rep"]) for r in rows]
texts = json.load(open(f"{out}/contexts.json"))
expected = {(s, c["ctx"], r) for s, v in texts.items() for c in v["contexts"] for r in range(1, 11)}
print(f"answers {len(keys)}, different {len(set(keys))}, expected {len(expected)}, missing {len(expected - set(keys))}")
fails = list(csv.DictReader(open(f"{out}/fails.csv")))
tries = Counter((r["sample"], int(r["ctx"]), int(r["rep"])) for r in fails if r["kind"] == "model")
for k in sorted(expected - set(keys)):
    print(f"missing {k[0][:8]} ctx {k[1]} rep {k[2]}: answers not valid {tries[k]} (abandoned at 3)")
print(f"failed attempts (answers not valid) {sum(tries.values())}, service errors "
      f"{sum(r['kind'] in ('service', 'outage') for r in fails)}")
# the order rebuilt here, independently of the script: the list report -> text -> repetition, shuffled with seed 1
order = [(s, c["ctx"], r) for s, v in texts.items() for c in v["contexts"] for r in range(1, 11)]
random.Random(1).shuffle(order)
pos = {k: i for i, k in enumerate(order)}
print(f"position saved = position in the order rebuilt here: {sum(pos[k] == r['pos'] for k, r in zip(keys, rows))} "
      f"of {len(rows)}")
# answers written in the order of the calls: with 4 calls at a time and retries, a call may end a little later
late = [i - pos[k] for i, (r, k) in enumerate(sorted(zip(rows, keys), key=lambda x: x[0]["started"]))]
print(f"calls sorted by start time: largest distance from the shuffled position {max(map(abs, late))} places")
span = defaultdict(list)
for k in keys:
    span[k[:2]].append(pos[k])
d = [max(v) - min(v) for v in span.values()]
print(f"10 calls of one text, distance in places between the first and the last: mean {sum(d) / len(d):.0f}, "
      f"smallest {min(d)}, of {len(order)} places")
EOF

echo "== 4. report rebuilt with --report-only"
cp $OUT/report.md "$T/first.md"
python3 run_multi.py $OPTS --report-only > /dev/null
cmp -s $OUT/report.md "$T/first.md" && echo "identical to the first" || echo "DIFFERENT from the first"
echo "== the new parts of the report of the simulation"
grep -E "^- Order of the calls|^Precision threshold|^Mean absolute" $OUT/report.md
sed -n '/^## Dependence/,/^## Per report/p' $OUT/report.md | grep -v "^## Per report"
sed -n '/^## When the calls/,/^## Failures/p' $OUT/report.md | grep -v "^## Failures"

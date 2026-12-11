#!/usr/bin/env bash
# The simulation of run_multi.py with the fake a-graph (no model called, no cost), on a copy in a temporary folder:
# a stop with Ctrl+C after 20 seconds, a last line then cut by hand, the resume to the end, the count of the answers,
# the report rebuilt with --report-only and compared. Run from this folder: bash simulate.sh > simulate_out.txt
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../.." && pwd)"
T="$(mktemp -d)"
trap 'rm -rf "$T"' EXIT
ln -s "$ROOT/benchmark-1-2" "$T/benchmark-1-2"
ln -s "$ROOT/benchmark-3" "$T/benchmark-3"
mkdir "$T/multi-input-test"
cp "$ROOT/multi-input-test/run_multi.py" "$T/multi-input-test/"
cd "$T/multi-input-test"
export A_GRAPH="$HERE/fake_agraph.py"
OUT=results/haiku-5.5-cloud
echo "== first start, stopped with Ctrl+C after 20 seconds"
timeout -s INT 20 python3 run_multi.py > /dev/null || true
echo "answers after the stop: $(grep -c '' $OUT/answers.jsonl)"
printf '{"sample": "cut' >> $OUT/answers.jsonl
echo "== resume, after a last line cut by hand"
python3 run_multi.py | grep -E "incomplete|completed|not completed|stopped" | cut -c 21-
python3 - <<'EOF'
import json
keys = [tuple(json.loads(l)[k] for k in ("sample", "ctx", "rep")) for l in open("results/haiku-5.5-cloud/answers.jsonl")]
texts = json.load(open("results/haiku-5.5-cloud/contexts.json"))
expected = {(s, c["ctx"], r) for s, v in texts.items() for c in v["contexts"] for r in range(1, 11)}
print(f"answers {len(keys)}, different {len(set(keys))}, expected {len(expected)}, missing {len(expected - set(keys))}")
import csv
from collections import Counter
fails = list(csv.DictReader(open("results/haiku-5.5-cloud/fails.csv")))
tries = Counter((r["sample"], int(r["ctx"]), int(r["rep"])) for r in fails if r["kind"] == "model")
for k in sorted(expected - set(keys)):
    print(f"missing {k[0][:8]} ctx {k[1]} rep {k[2]}: answers not valid {tries[k]} (abandoned at 3)")
print(f"failed attempts (answers not valid) {sum(tries.values())}, service errors "
      f"{sum(r['kind'] in ('service', 'outage') for r in fails)}")
EOF
echo "== report rebuilt with --report-only"
cp $OUT/report.md "$T/first.md"
python3 run_multi.py --report-only > /dev/null
cmp -s $OUT/report.md "$T/first.md" && echo "identical to the first" || echo "DIFFERENT from the first"
echo "== the report of the simulation, from the controls to the per field table"
sed -n '/^## Controls/,/^## Per report/p' $OUT/report.md | grep -v "^## Per report"

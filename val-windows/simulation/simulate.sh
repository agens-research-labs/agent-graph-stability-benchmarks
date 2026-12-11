#!/usr/bin/env bash
# Simulation of run_val.py with the fake a-graph (10 December 2026): no model is called.
# Runs a copy of run_val.py in a temporary folder that links the folders it reads, so nothing is written in the real
# val-windows/results/. Steps: a stop with Ctrl+C; a stop with kill -9 and a half line at the end of answers.jsonl;
# the resumption to the end; the count of the answers; a mixed-up session file must stop everything; --report-only
# twice gives the same out.txt; the credit running out must stop everything (added 10 December 2026).
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
PROJECT="$(cd "$HERE/../.." && pwd)"
SIM="$(mktemp -d)"
trap 'rm -rf "$SIM"' EXIT
for d in benchmark-1-2 benchmark-3 rules-unseen split-graph-test; do ln -s "$PROJECT/$d" "$SIM/$d"; done
mkdir "$SIM/val-windows"
cp "$PROJECT/val-windows/run_val.py" "$SIM/val-windows/"
export A_GRAPH="$HERE/fake_agraph.py"
cd "$SIM/val-windows"

echo "== 1. start, then Ctrl+C after 15 s"
setsid -w python3 run_val.py > run1.txt 2>&1 &
PID=$!; sleep 15; kill -INT -- -$PID; wait $PID
tail -n 2 run1.txt

echo "== 2. resume, then kill -9 after 15 s, and a half line at the end of answers.jsonl"
setsid -w python3 run_val.py > run2.txt 2>&1 &
PID=$!; sleep 15; kill -9 -- -$PID; wait $PID 2>/dev/null
LAST=$(ls -d results/*/ | tail -n 1)
printf '{"sample": "cut' >> "$LAST/answers.jsonl"
grep -m1 "runs to do" run2.txt

echo "== 3. resume to the end"
python3 run_val.py > run3.txt 2>&1
grep -E "taken away|runs to do|stopped" run3.txt
python3 - <<'EOF'
import json
from collections import Counter
for m in ("gemma4-31b-cloud", "haiku-5.5-cloud"):
    keys = [(r["sample"], r["rep"]) for r in map(json.loads, open(f"results/{m}/answers.jsonl"))]
    c = Counter(keys)
    print(f"{m}: {len(keys)} lines, {len(c)} different (report, repetition), {len({k[0] for k in c})} reports, "
          f"repetitions {sorted({k[1] for k in c})}, lines written twice {sum(v > 1 for v in c.values())}")
EOF
cp out.txt out1.txt
python3 run_val.py --report-only > /dev/null
cmp out.txt out1.txt && echo "report-only again: out.txt identical"
grep -E "^Answers|^Coverage|^All" out.txt

echo "== 4. a mixed-up session file stops everything"
rm -rf results/gemma4-31b-cloud
FAKE_MIX=1 python3 run_val.py --model gemma4-31b-cloud > run4.txt 2>&1
grep -E "fatal|stopped" run4.txt | head -n 3
echo "answers saved: $(cat results/gemma4-31b-cloud/answers.jsonl 2>/dev/null | wc -l)"

echo "== 5. the credit runs out: everything stops at the first failure"
rm -rf results/haiku-5.5-cloud
FAKE_CREDIT=1 python3 run_val.py --model haiku-5.5-cloud > run5.txt 2>&1
grep -E "fatal|stopped" run5.txt | head -n 5
echo "failed attempts: $(cat results/haiku-5.5-cloud/fails.csv | wc -l), answers saved: $(cat results/haiku-5.5-cloud/answers.jsonl 2>/dev/null | wc -l)"

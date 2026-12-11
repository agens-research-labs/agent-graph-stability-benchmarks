#!/usr/bin/env bash
# Simulation of run_val_rules.py with the fake a-graph (10 December 2026; both models, after Haiku was added): no
# model is called.
# Runs a copy of run_val_rules.py in a temporary folder that links the folders it reads, so nothing is written in the
# real benchmark-4-val/results/. Steps: a stop with Ctrl+C; a stop with kill -9 and a half line at the end of
# answers.jsonl; the resumption to the end; the answers counted and the order checked; --report-only twice; a resume
# with the script changed must be refused; the credit running out and an outage of the service must stop everything.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
PROJECT="$(cd "$HERE/../.." && pwd)"
SIM="$(mktemp -d)"
trap 'rm -rf "$SIM"' EXIT
for d in benchmark-1-2 benchmark-4 rules-unseen; do ln -s "$PROJECT/$d" "$SIM/$d"; done
mkdir "$SIM/benchmark-4-val"
cp "$PROJECT/benchmark-4-val/run_val_rules.py" "$SIM/benchmark-4-val/"
export A_GRAPH="$HERE/fake_agraph.py"
cd "$SIM/benchmark-4-val"
OUT=results/gemma4-31b-cloud
OUTH=results/haiku-5.5-cloud

echo "== 1. start, then Ctrl+C after 20 s"
setsid -w python3 run_val_rules.py > run1.txt 2>&1 &
PID=$!; sleep 20; kill -INT -- -$PID; wait $PID
grep -m1 "runs to do" run1.txt; tail -n 1 run1.txt

echo "== 2. resume, then kill -9 after 20 s, and a half line at the end of answers.jsonl"
setsid -w python3 run_val_rules.py > run2.txt 2>&1 &
PID=$!; sleep 20; kill -9 -- -$PID; wait $PID 2>/dev/null
LAST=$(ls -d results/*/ | tail -n 1)
printf '{"sample": "cut' >> "$LAST/answers.jsonl"
grep -m1 "runs to do" run2.txt

echo "== 3. resume to the end"
python3 run_val_rules.py > run3.txt 2>&1
grep -E "taken away|runs to do|stopped" run3.txt
python3 - <<'EOF'
import json
from collections import Counter, defaultdict
for m in ("gemma4-31b-cloud", "haiku-5.5-cloud"):
    recs = [json.loads(l) for l in open(f"results/{m}/answers.jsonl")]
    keys = Counter((r["sample"], r["config"], r["rep"]) for r in recs)
    print(f"{m}: {len(recs)} lines, {len(keys)} different (report, configuration, repetition), "
          f"{len({k[0] for k in keys})} reports, configurations {dict(Counter(k[1] for k in keys))}, "
          f"lines written twice {sum(v > 1 for v in keys.values())}")
    pos = defaultdict(dict)
    for r in recs:
        pos[(r["sample"], r["rep"])][r["config"]] = r["pos"]
    print(f"{m}: pairs whose two runs are next to each other in the order: "
          f"{sum(abs(p['single'] - p['rules']) == 1 for p in pos.values())} of {len(pos)}")
EOF
for o in $OUT $OUTH; do grep -c . $o/fails.csv | xargs echo "$o: lines in fails.csv (header included):"; done

echo "== 4. --report-only twice"
cp $OUT/report.md report1.md; cp $OUTH/report.md report1h.md
python3 run_val_rules.py --report-only > /dev/null
cmp $OUT/report.md report1.md && cmp $OUTH/report.md report1h.md && echo "both report.md identical"
for o in $OUT $OUTH; do
  echo "-- $o"
  grep -E "^- Runs|^- Failed|^- Tokens|^- Time|^\| Mean entropy of the 26|^\| single|^\| rules|^- Entropy|^- Empty" $o/report.md
done

echo "== 5. a resume with the script changed is refused"
echo "# changed" >> run_val_rules.py
python3 run_val_rules.py 2>&1 | tail -n 1
sed -i '$ d' run_val_rules.py

echo "== 6. the credit runs out: everything stops at the first failure"
rm -rf results
FAKE_CREDIT=1 python3 run_val_rules.py --model haiku-5.5-cloud > run6.txt 2>&1
grep -E "fatal|stopped" run6.txt | head -n 5
echo "failed attempts: $(($(cat $OUTH/fails.csv | wc -l) - 1)), answers saved: $(cat $OUTH/answers.jsonl 2>/dev/null | wc -l)"

echo "== 7. the service is down: everything stops after the errors in a row of run.py, and Haiku does not start"
rm -rf results
FAKE_DOWN=1 python3 run_val_rules.py > run7.txt 2>&1
grep -E "outage|stopped" run7.txt | head -n 3
echo "failed attempts: $(($(cat $OUT/fails.csv | wc -l) - 1)), answers saved: $(cat $OUT/answers.jsonl 2>/dev/null | wc -l)"
ls results

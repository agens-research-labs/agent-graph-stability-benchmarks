# Width of the range of the answers

How wide is the range of the answers a node gives to the same request repeated, right or wrong. The measure, its
data and its comparisons are fixed in `PROTOCOL.md`, written before any computation.

No model is called. The script reads the answers saved by benchmark v4
(`benchmark-3/results/run_2026-12-01_12-17-56/`) and by the clef pilot
(`classifier-pilot/results-clef/answers.jsonl`), and modifies neither.

## Files

- `PROTOCOL.md`: question, distances per type of field, comparisons, limits, changes.
- `range_measure.py`: the computation. It reads and normalizes the answers with the functions of the benchmark
  (`benchmark-1-2/run.py`, read-only, through `benchmark-3/run_v4.py`).
- `out.txt`: the results.

## Rerun

```
cd range-measure
python3 range_measure.py
```

About one minute. The output is the same at every run (the bootstrap has a fixed seed).

## Checks

- Before writing `out.txt` the script recomputes the entropy of the short fields and the text dispersion of the long
  texts on the same documents, and stops if they differ from `benchmark-3/results/run_2026-12-01_12-17-56/report/metrics.csv`
  or from `benchmark-3/single_vs_fixed.txt`. Only the p-values corrected with Holm differ from the report, because
  here the comparisons are 13 (the joint entropy is left out) and there 14.
- Two runs gave the same `out.txt` (4 December 2026).

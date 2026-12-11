# Where the answers of split vary in benchmark v4

Model-free analysis, done on 1 December 2026 after benchmark v4 (gemma and Haiku), to see why the graph with split on
line numbers is not more stable than the single node: which lines change between the 10 repetitions of split, and
whether the text each agent receives changes with them.

It only reads saved files: `benchmark-1-2/data/test.csv` (text and labels), the answers of benchmark v4 in
`benchmark-3/results/run_2026-12-01_12-17-56/benchmark_v4/output/<model>/` (`split.jsonl`, `split_fixed.jsonl`,
`processed.csv`) and the windows in `benchmark-3/windows/<model>.json`. The numbered lines, the labelled lines and the
classes of the lines are those of `split-line-test/test_split_line.py`; the text of each agent is rebuilt with
`benchmark-3/utilities/rebuild_windows.py`. All are imported read-only. Only the reports complete (10 repetitions) in
a configuration are used: gemma 107, Haiku 108.

Run from this folder: `python3 split_variation.py > out.txt`. For every repetition the script checks that the
rebuilt text equals the section saved in `split.jsonl`
(the script stops otherwise).

## What `out.txt` holds, per model

- **A. Lines given by split.** For every report, field and line given in at least one repetition: stable (given in
  all 10) or unstable (in some). Classes as in split-line-test: labelled, same value, years, other field, near (at most
  2 lines from a labelled line), other; "field not labelled" when the field has no label in the report. Also the share
  of report × field where split gives some line in all 10 repetitions, in none, or in some.
- **B. Lines received by each agent** (its own section, after the windows): stable or unstable over the 10
  repetitions; an unstable line is "given by split" if split gave it for a field of the group in some repetition,
  otherwise "only added by a window".
- **C. Labelled short fields.** Whether at least one labelled line reaches the agent in all, some or none of the
  10 repetitions, and whether the full input text stays the same. The input of people and finances includes their
  group section and identity. The table gives mean answer entropy in split and split_fixed, in bits with the
  Miller-Madow correction and the benchmark's normalization.

## Limits

- C compares different report × field pairs (text the same against text that varies): an association, not a
  controlled test.
- Lines are classed against the labels of the CSV, which do not mark every occurrence of a value.

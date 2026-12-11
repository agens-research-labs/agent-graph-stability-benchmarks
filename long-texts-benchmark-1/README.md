# Long texts of benchmark 1: the check on empty answers

Model-free check, written on 5 December 2026, after the run, so not planned before it.

In benchmark 1 (run of 25 November 2026 in `benchmark-1-2/results/run_2026-11-25_13-50-47/`), the graph with
gpt-oss is more stable than the single node on both long texts (text dispersion, 1 - ROUGE-L). This check tells whether
the advantage comes from empty answers. It is the same check as `benchmark-4/long_texts.py`, applied to the single node
and the graph of benchmark 1, with all three models.

For every model and long text it gives the share of empty answers (no word) in the single node and in the graph, and
puts every report in one of two classes:

- never empty: all the repetitions of both configurations have some text;
- some empty: at least one empty answer in one of the two configurations.

For each class it gives the mean dispersion of the single node and of the graph, and the share of the difference,
single minus graph, summed over the reports, that comes from it. On the never empty reports only it gives the same
bootstrap interval and sign test as the report (not corrected). An empty answer against a non-empty one has
dispersion 1, two empty answers have dispersion 0.

The script imports `benchmark-1-2/run.py` read-only and only reads the saved answers.

```
cd long-texts-benchmark-1
python3 long_texts_b1.py > long_texts_b1_out.txt
```

## Result

Output in `long_texts_b1_out.txt` (two runs identical; the means over all the reports match the report of the run).

With gpt-oss the empty answers explain only part of the advantage:

- `accounting_basis`: empty in 26.4% of the answers of the single node and 32.5% of those of the graph; 73% of the
  advantage comes from the reports with some empty answer, but on the 62 never empty reports the graph is still more
  stable (0.108 against 0.169, p = 0.006);
- `objectives_and_activities`: 71% of the advantage comes from the reports with some empty answer; on the 82 never
  empty reports the difference is not significant (0.127 against 0.148, p = 0.064).

With gemma and Haiku the graph is not more stable than the single node on the long texts in the report, and the check
is given for completeness.

# Permutation test beside the sign test

Model-free analysis of 14 December 2026, on the answers already saved. No benchmark is run again and no saved result is
changed.

## Question

The benchmarks compare two configurations report by report: for every report the difference of a measure (mean entropy,
joint entropy, text dispersion) between the two, and over the reports the mean difference, its 95% bootstrap interval
and the exact two-sided sign test, corrected with Holm. The sign test only counts the directions of the differences.
This analysis adds, on exactly the same differences, a paired permutation test on their mean (sign flips), corrected
with Holm in the same families, and puts the two tests side by side.

## Protocol (written before the first run of the script)

1. **The same differences.** The script does not compute the differences again with code of its own. It calls the
   functions that write the reports of the benchmarks, from the saved answers:
   - benchmarks 1 and 2: `write_resume` of `benchmark-1-2/run.py` (run of 25 November 2026; gemma, gpt-oss,
     Haiku);
   - benchmark 3: `write_report` of `benchmark-3/run_v4.py` (run of 1 December 2026; gemma, Haiku);
   - benchmark 4: `write_report` of `benchmark-4/run_rules.py` (run of 4 December 2026; gemma, Haiku);
   - the replica of benchmark 4 on the validation partition: `report` of `benchmark-4-val/run_val_rules.py` (runs of
     10 December 2026; gemma, Haiku).

   While they run, `sign_test` and `holm` of the copy of `run.py` each of them uses are wrapped: the wrapper records the
   list of differences every comparison passes to the sign test, with the label of the comparison, its number of
   reports and its bootstrap interval, and the list of p-values every Holm correction receives. The files those
   functions write are kept in memory and never written.
2. **Controls, before any result.** The script stops at the first that fails.
   - Every report rebuilt in memory must be byte-identical to the saved one (`<model>.md` and `metrics.csv` of
     benchmarks 1 to 4, `report.md` of the replica). The saved reports of the replica name benchmark 4 by its folder
     in the working project, `rules-graph/`, while the script of this copy names it `benchmark-4/`; they are compared
     after that replacement only, the difference `bench.py` already declares for them.
   - Every Holm correction must receive the p-values of a run of consecutive recorded comparisons, found once only;
     these are the families.
   - The families must have the sizes of the paper (§3.5): 11 comparisons in benchmark 1, 14 in benchmark 2, 14 in
     benchmark 3, 21 in benchmark 4, and 8 in the replica (the Holm of its report), for every model.
   - Holm computed again on the recorded sign tests must give the p (Holm) of the reports.
   - The files of the four results folders and of the progress files have the same md5 before and after.
3. **Permutation test.** For every comparison, on its list of differences d (n reports, NaN already left out by the
   code of the benchmark, zero differences kept):
   - observed statistic: S = sum of d (the mean times n; n is the same in every permutation);
   - 10,000 permutations: every difference keeps its sign or changes it with probability 1/2, independently; the
     generator is `random.Random(20261214)`, started again for every comparison, so every comparison has the same
     sequence of draws and its p-value does not depend on the order of the comparisons;
   - two-sided p = (1 + number of permutations with |S*| ≥ |S| − 10⁻¹²) / (10,000 + 1). The +1 counts the observed
     assignment, so p is never 0 (smallest possible p 1/10,001 ≈ 0.0001); 10⁻¹² is the tolerance of the sign test,
     so that sums equal up to rounding count as equal.
   - The null hypothesis is that, report by report, the difference is symmetric around zero: its sign is exchangeable.
4. **Holm.** In every family, separately for the sign test and for the permutation test, with `holm` of `run.py`.
5. **What is outside.** The comparisons not corrected with Holm in the reports (for example `single_vs_fixed.py`, the
   covered pairs of `empties.py` and of the replica, `long_texts.py`) and the rows of benchmark 4 that the replica
   recomputes on the test partition as its own control: they belong to no family of the paper.

Note on point 2, written after the script: the script checks the md5 of every file of the four benchmark folders
(`benchmark-1-2/`, `benchmark-3/`, `benchmark-4/`, `benchmark-4-val/`), not only of their results folders and progress
files: a wider check than the one written above. In this copy it leaves out the lock files and the caches of Python
(see Published copy below); in the folders of the package it checks 275 files.

## Files

- `permutation_test.py`: the script; it imports the scripts of the four benchmarks read-only and writes nothing but its
  standard output.
- `out.txt`: its output.
- `README.md`: this file.

## Command

    python3 permutation_test.py > out.txt

Run from any folder: the paths are taken from the place of the script. No key, no model, no network. It ran with
Python 3.12.13 and PyYAML 6.0.3; about 12 minutes in this package, almost all of it spent rebuilding the reports.
`python3 bench.py verify permutation-test` runs it in a copy of `paper_results/` and compares `out.txt`.

## Output

`out.txt`: the controls, then one table per family (benchmark and model), then the comparisons where only one of the
two tests has a p corrected with Holm below 0.05. Columns: the comparison, with its two configurations in parentheses;
reports, the number of differences; mean difference, first configuration minus the second, as in the reports;
95% bootstrap interval, the one of the report; p of the sign test; p of the permutation test; the two p corrected with
Holm in the family.

## Runs of 14 December 2026

In the working project the script ran twice, with identical output; in this package the final version of this copy
ran twice, with identical output, which is the `out.txt` here. Every control
passed: 16 reports rebuilt in memory and byte-identical to the saved ones; 12 families (benchmarks 1 and 2 with gemma,
gpt-oss and Haiku, benchmarks 3 and 4 and the replica with gemma and Haiku) of 11, 14, 14, 21 and 8 comparisons;
Holm of the sign tests equal to the reports; 275 files unchanged (284 in the working project).

## Result

Over the 161 comparisons, the two tests give a p corrected with Holm on different sides of 0.05 in 11 (listed at the
end of `out.txt`): 8 below 0.05 only with the permutation test, 3 only with the sign test. For the main measure, the
mean entropy of the 26 short fields, they agree in 13 of the 14 comparisons of single node against graph; the one that
differs is benchmark 4 with gemma, single node against graph B (rules_people3): sign test 0.198, permutation test
0.0021.

With 10,000 permutations the smallest p is 1/10,001, so after Holm the smallest p of a family is the size of the family
times 0.0001 (for example 0.0014 in the families of 14): at that value the p of the permutation test is a bound, not
an estimate.

## Published copy

This folder is a copy of `permutation-test/` of the working project, with the folder names of the paper in the code
(`realkie-containment/` → `benchmark-1-2/`, `benchmark-v4/` → `benchmark-3/`, `rules-graph/` → `benchmark-4/`,
`rules-graph-val/` → `benchmark-4-val/`) and two changes: the comparison of the two reports of the replica described
above, and the check of the md5, which leaves out the lock files the scripts make at every start and the caches of
Python, as `bench.py` does, since `verify` runs other scripts of these folders first. In the working project the script
ran twice on 14 December 2026 with identical output. Here `out.txt` differs from the one of the working project only in
two lines of the controls: the sentence on the reports of the replica and the number of files checked (275, against
284 in the folders of the working project, which hold other files); every table is identical.

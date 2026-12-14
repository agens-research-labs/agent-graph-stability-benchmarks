# Response disagreement: protocol

Written on 14 December 2026, before any script and before any count on the answers. No model is called, no benchmark
is run again, and no saved file is changed. The analysis is exploratory: no hypothesis is fixed in advance, no p-value
is computed, no Holm correction is applied. The tests of the benchmarks stay those of their reports, on entropy.

## Questions

1. How many report × field pairs give the same normalized answer in all the repetitions?
2. What is the probability that two distinct repetitions of a pair disagree?
3. How is the observed stability associated with the correspondence with the annotations?

Questions 1 and 2 are asked on benchmarks 1, 2, 3 and 4 and on the validation replica of benchmark 4. Question 3 only
on benchmark 4, test and validation.

## Data

All read only; the scripts of the benchmarks are imported, never changed. Each benchmark is read with its own copy of
`benchmark-1-2/run.py`, as `permutation-test/permutation_test.py` does, because `run_v4.py` and `run_rules.py`
change the configurations of the module they import.

| Benchmark | Results | Models | Configurations | Answers read with |
|---|---|---|---|---|
| 1 | `benchmark-1-2/results/run_2026-11-25_13-50-47/benchmark_1/` | gemma, gpt-oss, Haiku | single, graph, graph_fixed | `run.state_of`, `run.read_answers` |
| 2 | `benchmark-1-2/results/run_2026-11-25_13-50-47/benchmark_2/` (single read from benchmark 1, as its report does) | gemma, gpt-oss, Haiku | single, split, split_fixed | same |
| 3 | `benchmark-3/results/run_2026-12-01_12-17-56/` | gemma, Haiku | single, split, split_fixed | same, through `run_v4.py` |
| 4, test | `benchmark-4/results/run_2026-12-04_14-18-03/` | gemma, Haiku | single, A (`rules`), B (`rules_people3`) | same, through `run_rules.py` |
| 4, validation | `benchmark-4-val/results/<model>/answers.jsonl` | gemma, Haiku | single, A | `run_val_rules.done_of` |

Annotations (question 3 only): column `labels` of `benchmark-1-2/data/test.csv` and `rules-unseen/data/val.csv`,
with the annotated items, the hand equivalences of the lists (`annotation-agreement/list_equivalences.csv`) and the
criteria of `annotation-agreement/criterion.py`, all imported from `annotation-agreement/` unchanged.

Fields: the 26 short fields. The two long texts are left out: their measure in the benchmarks is the dispersion of the
text, and two long answers are almost never identical.

## Definitions

- **Answer of a repetition.** The value of the field given by the node that holds it in that configuration (`single`;
  the group for benchmarks 1 to 3; `run_rules.node_of` for benchmark 4), normalized with `run.value` of the field: text
  with `run.norm_text`, amounts with `run.norm_amount` (value and sign), lists as the sorted set of their normalized
  items joined by " | ". These are exactly the values the reports give to `run.entropy`. An empty answer is the empty
  string after normalization; two empty answers are equal.
- **Invariant pair** (question 1): the R answers of the pair are all equal (one distinct value). Otherwise the pair is
  **variable**. With the Miller-Madow correction of `run.entropy`, invariant is the same as entropy 0; the script
  checks it on every pair.
- **Disagreement probability** (question 2): for a pair with R answers, D = (number of pairs of repetitions with
  different answers) / (R(R−1)/2). With R = 10 the denominator is 45. D is 0 for an invariant pair and 1 when all the
  answers differ. The script computes it by counting the pairs of repetitions and checks it against the equivalent
  form 1 − Σₖ nₖ(nₖ−1) / (R(R−1)), where nₖ is the number of repetitions with the k-th distinct answer.

## Questions 1 and 2

### Comparisons

The comparisons of the original reports whose measure is the mean entropy of a set of short fields, with the same two
configurations, the same reports and the same sets of fields; entropy is replaced by the two measures above.

| Benchmark | Comparisons (per model) |
|---|---|
| 1 | single vs graph: the 26 short fields, each of the 5 groups; graph vs graph_fixed: people, finances |
| 2 | single vs split: the 26 short fields, each of the 5 groups; split vs split_fixed: each of the 5 agents |
| 3 | as benchmark 2; and single vs split_fixed: the 26 short fields, each of the 5 groups |
| 4, test | single vs A and single vs B: the 26 short fields, each of the 5 groups; A vs B: the 7 fields of people, the fields of examiner (3), trustees (2) and others (2), the control of the 19 other short fields |
| 4, validation | single vs A: the 26 short fields, each of the 5 groups |

Main row of every benchmark and model: the 26 short fields, single against the graph. The other rows are secondary.
The joint entropy and the dispersion of the long texts are not taken over: they are not measures of single fields.

The answers of single in benchmark 2 are those of benchmark 1, so the single columns of the two are the same.

Benchmark 3, single vs split_fixed: the comparison of `benchmark-3/single_vs_fixed.py` (decided after the run of
benchmark 3, outside its Holm family), with its reports; its row of the 26 short fields is a second main row of
benchmark 3. The groups are added here with the same reports.

### Reports and repetitions

As in the original reports: a comparison uses the reports with all R repetitions valid in both configurations
(`complete_in`), each repetition with the last line of its file (`run.read_answers`). The script prints the number of
reports of every comparison and stops if it differs from the column `samples` of the original `metrics.csv` (benchmarks
1 to 4) or the column `Reports` of `report.md` (validation).

### Measures

For every comparison and configuration:
- per report: share of the pairs of the field set that are invariant, and mean D over the same pairs;
- over the reports: mean of the per-report values; difference per report, first configuration minus the second, its
  mean and a 95% interval by paired bootstrap over the reports (`run.bootstrap`: 4,000 resamples, `Random(0)`, as in
  the benchmarks);
- pooled: share of invariant pairs and mean D over all the pairs together, with their number.

For the main row, also the number of invariant pairs and the distribution of D in classes: 0; above 0 up to 0.2
(one answer out of ten different gives D = 0.2); above 0.2 up to 0.5; above 0.5. These classes are written here before
any count and are descriptive only.

Beside every invariant share, the invariant pairs whose answer is empty, because an agent that always answers empty is
invariant without doing its work (the control of the empty values in the benchmarks). Two shares, always labelled with
their denominator and never merged:
- invariant and empty pairs / all the pairs of the set;
- invariant and empty pairs / the invariant pairs of the set.

The first says how much of the set is stable by being empty; the second how much of the stability comes from empty
answers.

### Reproduction of the published figures

On benchmark 4, test, configuration single, all 108 reports × 26 short fields (2,808 pairs), pooled share of invariant
pairs: it must be 92.1% for gemma and 85.9% for Haiku (one decimal), the figures of `overlap-count/out.txt`, or the
script stops.

## Question 3

### Scope

Benchmark 4 only: test (single, A, B) and validation (single, A), gemma and Haiku, the 26 short fields.

### Comparisons and classes

As in `annotation-agreement/`: test single vs A, single vs B, A vs B (all pairs, and per class only the pairs with the
same class in A and B); validation single vs A. Classes covered, missed and unlabelled from the code of
`benchmark-4/empties.py` (test) and `run_val_rules.classes` (validation); in a comparison with single every pair takes
the class of the graph. The script must find again 1,577 / 130 / 1,101 (test A), 1,568 / 139 / 1,101 (test B),
1,638 / 109 / 1,061 (validation A), or stop.

### Category of one answer, on labelled pairs (covered and missed)

Computed with `measure` of `annotation-agreement/annotation_agreement.py`, imported: one-to-one matching of the
returned items with the annotated items, strict criterion as main, lenient as sensitivity. With k the annotated items
matched, n the annotated items and m the returned items (distinct normalized items of the answer):

| Category | Single-value fields | List fields |
|---|---|---|
| Empty | `run.value` is "" | `run.value` is "" |
| Full | k = 1 | k = n and m = k |
| Full with additional items | not possible | k = n and m > k |
| Partial | not possible | 0 < k < n and m = k |
| Partial with additional items | not possible | 0 < k < n and m > k |
| Non-empty without match | k = 0 | k = 0 |

"Full" and "Full with additional items" together are the lists complete of `annotation-agreement/`; "Full" alone is
the lists exact. Additional items are never called errors: the annotations do not mark every value, so an additional
item can be a true value not annotated. They are also split, as in `annotation-agreement/`, by whether their text
occurs in the report after `clean.py`.

An answer non-empty after `run.value` with no returned item, or empty with returned items, stops the script.

### Category of one pair

- **Invariant pair** (definition above): it takes the category of its answer. The matching works on the raw answer, so
  two answers equal after `run.value` could in principle fall in different categories (for example a date written in
  two ways that the strict criterion reads differently). Such pairs are counted apart as "invariant, category not
  constant" and printed one by one; they are not forced into a category.
- **Variable pair**: three pair-level categories, by its best repetition:
  - at least one repetition Full or Full with additional items;
  - no repetition full, at least one Partial (with or without additional items);
  - no repetition matches any annotated item (all empty or non-empty without match).

  Beside them, a second classification by the number of full answers (Full or Full with additional items):
  - every answer full (the answers differ but all of them correspond to the annotations, for example two annotated
    mentions written differently);
  - some answers full;
  - no answer full.

  Because "some answers full" still joins a pair with 9 full answers out of 10 and a pair with 1 out of 10, the
  variable pairs are also counted by their number of full answers, 0 to R, in a table; the per-report and pooled
  shares of full answers among the answers of variable pairs are given too. Last, the share of the answers of
  variable pairs in each answer category, and how many variable pairs mix a full answer with an empty one.

### Unlabelled pairs

No judgment of correctness. Four categories only: invariant empty, invariant non-empty, variable with every answer
non-empty, variable with empty and non-empty answers.

### Measures and aggregation

For every comparison, class and configuration: the share of pairs in each pair category, per report (mean over the
pairs of the class in the report, then over the reports; reports with no pair in the class left out and counted) and
pooled (over all the pairs of the class). Paired difference per report, first configuration minus the second, with the
95% bootstrap interval of `run.bootstrap`. On labelled pairs, also the cross table invariant/variable × category, per
configuration.

As in `annotation-agreement/`, the labelled pairs are reported all together and without the labels damaged by OCR
(dates with no full date among the mentions, amounts with no digit), whose number is printed.

### Coherence with annotation-agreement

Before any table of question 3, from the same per-answer measures, the script rebuilds with the functions of
`annotation_agreement.py` (`table`, `per_report`, `pooled`) the rows "Recall, strict", "Recall, lenient", "Empty
answers", "Lists complete" and "Lists exact" of every comparison and class, and checks them, with their columns
Reports and Answers, against the saved `annotation-agreement/report.md` (md5 `ecba93a5e1883a09e4cecefbc2b259d1`).
It also checks that the answer categories add up: Empty + Full + Full with additional items + Partial + Partial with
additional items + Non-empty without match = all the answers of the class, and that, pooled, (Full + Full with
additional items) on list answers equals "Lists complete" and Full on list answers equals "Lists exact". Any
difference stops the script.

## Controls

The script stops at the first failure, before measuring.

1. Inputs untouched: md5 of every file of the folders read (`benchmark-1-2/`, `benchmark-3/`, `benchmark-4/`,
   `benchmark-4-val/`, `rules-unseen/`, `context-test/`, `range-measure/` (read by the criterion of `annotation-agreement/`),
   `annotation-agreement/`, `overlap-count/`), before and after.
2. Original reports rebuilt: for every comparison of questions 1 and 2, the mean entropy of the two configurations and
   their difference, computed from the answers read, must equal the columns `mean_a`, `mean_b` and `difference` of the
   original `metrics.csv` (three decimals), the row of `report.md` (validation) or the row of
   `benchmark-3/single_vs_fixed.txt` (benchmark 3, single vs split_fixed, 26 short fields; its groups have no saved
   row). This checks that the answers, the
   reports, the nodes and the normalizations are those of the benchmarks.
3. Denominators: per comparison, reports × fields of the set = pairs; pairs × R = answers; every pair has exactly R
   answers (R = 10, from the configuration of each benchmark); in question 3, 108 reports, 2,808 pairs per
   configuration and model, the three classes add up to 2,808.
4. Definitions: invariant ⇔ entropy 0 ⇔ D = 0, on every pair; D by counting = D by the formula, on every pair
   (tolerance 10⁻¹²).
5. Published figures: 92.1% and 85.9% above.
6. Coherence with `annotation-agreement/` above.
7. `test_disagreement.py` (stdlib `unittest`), hand-written cases:
   - D: 10 equal answers → 0; 9 + 1 → 9/45 = 0.2; 5 + 5 → 25/45; 10 different → 1; 10 empty → 0; 8 empty + 2 equal →
     16/45; two lists with the same items in another order and case → equal (through `run.value`);
     `12,345` and `12345.00` → equal; `(500)` and `500` → different;
   - invariant: the cases above, and a list of R = 2;
   - answer categories: one case for each cell of the table of categories, including a list with all items matched and
     one additional item, a list with one of two items matched and none additional, a list whose only item has no
     match, and an empty list;
   - pair categories: an invariant pair, a variable pair with one full repetition and nine empty, a variable pair with
     only partial and empty repetitions, a variable pair with no match.
8. Repeatability: a second run gives identical `out.txt` and `report.md`; the md5 of both are written in this file.

## Files

- `PROTOCOL.md`: this protocol.
- `measures.py`: the definitions (invariant, D, classes of D, categories of answers and pairs).
- `response_disagreement.py`: reads, checks, measures; writes `out.txt` and `report.md`.
- `test_disagreement.py`: unit tests.
- `out.txt`: controls, then the tables per field and group.
- `report.md`: the tables per benchmark, model and comparison (questions 1 and 2) and per comparison and class
  (question 3).

Commands, from this folder:

    python3 test_disagreement.py
    python3 response_disagreement.py

## Limits and their weight

| Limit | Weight |
|---|---|
| Invariant is not correct: an answer can be the same in all repetitions and differ from the annotation, or be empty | None on questions 1 and 2, which measure stability only; question 3 measures this association, and the invariant empty pairs are shown apart |
| The annotations do not mark every value: additional items and unlabelled pairs can hold true values | Restricts question 3: it measures correspondence with the annotations, not accuracy |
| Two answers are equal only after the normalization of the benchmarks; answers that differ by OCR or wording count as different | Low: it is the definition the entropy of the benchmarks already uses, so the measures stay comparable with them |
| Ten repetitions: a pair invariant in ten could differ in more; D has steps of 1/45 | Low: same repetitions as the benchmarks; declared |
| The analysis was decided after the results of the benchmarks | Low: declared, exploratory, no test |
| Question 3 only on benchmark 4 | Restricts question 3 to the graphs whose agents read lines chosen by code; benchmarks 1 to 3 have no coverage classes |

## Out of scope

The long texts; a test of the differences; any change of the definition of containment, of the criterion of
correspondence or of the benchmarks; any call of a model. The classes of D are descriptive and are not thresholds of
containment.

## Changes

- 14 December 2026, after the review of the protocol, before any script and any count. The reviewer approved the five
  choices (gpt-oss included; long texts and joint entropy left out; no test and no Holm; invariant pairs with a category
  not constant counted apart; classes of D, descriptive only) and asked three additions, made above: (1) the variable
  pairs are also classified by their number of full answers (all, some, none), with the table of the counts 0 to R;
  (2) benchmark 3, single vs split_fixed, as in `benchmark-3/single_vs_fixed.py`; (3) the invariant and empty pairs
  over all the pairs and over the invariant pairs, both reported. Control 2 extends to the new comparison: its row of
  the 26 short fields must give again the mean entropies and the difference of `benchmark-3/single_vs_fixed.txt`.
  To set apart the pairs with 9 and 1 full answers out of 10, which "some answers full" still joins, the variable
  pairs are also counted by their number of full answers, 0 to R.
- 14 December 2026, implementation, before the first run. The definitions are in a file of their own, `measures.py`
  (pure functions, no file read), imported by the script and by the tests. In the tables of question 3 every share has
  the pairs of the class as denominator, except the row "Full answers / answers of variable pairs".

## Run

14 December 2026. `test_disagreement.py`: 10 tests, all passed. `response_disagreement.py`: every control passed,
about 6 minutes:
- published figure: 2,586 of 2,808 invariant pairs with gemma (92.1%), 2,411 of 2,808 with Haiku (85.9%);
- mean entropies and reports equal to the original rows in every comparison that has one (benchmark 1: 8 per model;
  benchmark 2: 11; benchmark 3: 11 in `metrics.csv` and 1 in `single_vs_fixed.txt`, while the 5 groups of single vs
  split_fixed have no saved row; benchmark 4: 17; validation: 6);
- 176 rows of `annotation-agreement/report.md` rebuilt from the measures of this script and found in the same section;
- invariant pairs with a category not constant: 0 in every model, partition and criterion;
- md5 of every file of the folders read: the same before and after.

Two deliberate breaks, on a copy of the script outside this folder, were stopped before anything was written: the
published figure changed to 92.0%; and the answers cut to three characters inside the measure of the comparisons,
stopped by control 2 at the first comparison (benchmark 1, gpt-oss).

Two runs gave identical files: md5 `out.txt` 0afd95302e7c9670088eaa6f044a1929, `report.md`
78859c10b0eab56006a5b7a249862959.

## Published copy

This folder is a copy of `response-disagreement/` of the working project, with the folder names of the paper
(`benchmark-1-2/`, `benchmark-3/`, `benchmark-4/`, `benchmark-4-val/`); the snapshot of the folders read also skips the
locks the scripts make at every start. Run here on 14 December 2026: 10 unit tests passed, and two runs of
`response_disagreement.py` gave `out.txt` and `report.md` byte-identical to those of the working project.

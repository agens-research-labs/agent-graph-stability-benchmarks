# Width of the range of the answers: protocol

Fixed on 4 December 2026, before any computation. Any later change goes in "Changes" below, with its date and reason.

This measure is kept apart from the benchmarks. It runs no model: it reads answers already saved by other folders,
which it does not modify.

## Question

How wide is the range of the answers a node gives to the same request repeated? A node is stable when its answers
stay within a narrow range, whether they are right or wrong. The width does not depend on the labels.

The entropy used in the benchmarks (notes, section 1) counts how many different answers there are and how often, but
not how far apart they are: for it "Horsham" and "Horsham, West Sussex" are as different as "Horsham" and "London".
The width measures the distance between the answers.

## Data

- Benchmark v4: `benchmark-3/results/run_2026-12-01_12-17-56/benchmark_v4/output/<model>/` (`single.jsonl`,
  `split.jsonl`, `split_fixed.jsonl`). The answers are read as the benchmark report reads them (`run.py`, function
  `read_answers`): for every repetition listed in `processed.csv`, the last line of its file. A document is used when
  it has all 10 repetitions in all three configurations: 108 documents with Haiku, 107 with gemma. The gemma document
  e2f2a9ad has all 10 repetitions only in single, so it never enters a comparison, as in the v4 report and in
  `single_vs_fixed.py`. The value of a field is taken from the node that gives it: `single` in single, the agent of the
  field's group in split and split_fixed.
- The clef pilot: `classifier-pilot/results-clef/answers.jsonl`.

## Distance between two answers of a field

Every distance goes from 0 (same answer) to 1. The short fields are first normalized as in the benchmark (`run.py`,
function `value`: lower case, punctuation replaced by a space except `. / - £ $ € %`, ordinal suffixes removed;
amounts reduced to the first number with its sign; lists turned into sets of normalized elements). The long texts are
not normalized: as in the benchmark, ROUGE-L compares their words in lower case.
Two empty answers have distance 0; an empty answer and a non-empty one have distance 1.

| Type of field | Distance |
|---|---|
| text | Levenshtein distance between the two normalized texts, divided by the length of the longer one |
| date | when both answers are a full date (day, month, year): days between them divided by 365, at most 1; otherwise the distance between texts |
| amount | absolute difference divided by the larger absolute value, at most 1; two zeros have distance 0 |
| list | share of elements not in common: 1 − (elements in both) / (elements in either), on the normalized elements |
| long text | 1 − ROUGE-L, as the dispersion of the benchmark (`run.py`, function `rouge_l`) |

Reasons:
- The similarity used by the recognition criterion (`difflib`) is not symmetric. In the v4 answers used here, the
  pairs of different non-empty answers of a text field are 8,590; in 164 of them the value from A to B differs from
  the value from B to A, by up to 0.154. A width needs a symmetric distance, hence Levenshtein.
- Of the 10,208 non-empty date answers, 806 are not a valid full date in the formats below: 474 are OCR text copied
  as it is ("lq nay 2020"), 254 have only month and year ("mar 2020"), 77 only the year ("2018"), and one is a date
  that does not exist ("29 february 2017"). For these the text distance is used.
- After the normalization all 34,291 non-empty amount answers are numbers.

Date formats read on the normalized value (so case, commas and ordinal suffixes do not matter): `31 december 2019`,
`31 dec 2019`, `december 31 2019`, `31/12/2019`, `31/12/19`, `31.12.2019`, `31-12-2019`, `31 12 2019`, `2019-12-31`.

## Width of a field

For a document, a configuration and a field, the 10 answers give 45 pairs.
- **Mean width**: the mean distance over the 45 pairs. Main measure.
- **Maximum width**: the largest distance among the 45 pairs, reported beside it. One single distant answer is enough
  to raise it.

## Comparisons

The comparisons of the benchmark v4 report (`benchmark-3/run_v4.py`, function `write_report`), with its statistics:
mean over the fields of each document; difference paired on the documents complete in both configurations; 95%
interval with the bootstrap on the documents (`run.bootstrap`); exact sign test (`run.sign_test`). For each model:
- single against split: the 26 short fields together, and each of the 5 groups;
- the two long texts, single against split: their width is the text dispersion the report already gives, and it is
  repeated unchanged;
- each of the 5 agents in split against the same agent in split_fixed (total and own component; the difference is the
  part received from split).

These are 13 comparisons per model, with the Holm correction over the 13 (`run.holm`). The report also has the joint
entropy of the 26 fields, which has no counterpart in width and is left out.

Apart, as in `benchmark-3/single_vs_fixed.py`: single against split_fixed on the 26 short fields, one comparison per
model, without correction.

Entropy and width are reported side by side. The entropy results of the benchmark do not change.

## The classifier (clef pilot)

For each line, clef gives a probability for each of the 5 sections and for "none". The probabilities are rounded to 4
decimals, and their sum goes from 0.9998 to 1.0002: they are first divided by their sum. Between two repetitions the
distance is the Jensen–Shannon divergence of the two distributions, with the logarithm in base 2 (from 0 to 1). It is symmetric and
stays finite when a probability is zero, unlike the Kullback–Leibler divergence. Per line: the mean and the maximum
over the 3 pairs of repetitions. Reported: median, 90th percentile and maximum over the lines, separately for the
lines whose chosen section changes and for the others.

## What the width does not say

A narrow range does not mean that the node does its task. laya, in the classifier pilot, gave identical answers in
every repetition while putting 98.7% of the lines in one section (line alone, `classifier-pilot/report.md`). The share of empty values stays as control
measure, as in the benchmark.

## Limits declared in advance

| Limit | Weight for the paper |
|---|---|
| In lists an element written differently ("R. W. H. Crawford" and "R Crawford") counts as an element not in common | **Low.** It widens the range of the 6 list fields of the 26 short ones (trustee names and titles, donors, employees, events, projects). How much is not measured. |
| The distance for each type is a choice | **Low.** It is fixed here before any computation, and entropy is reported beside it. |
| Dates that are not full fall back on the text distance | **Low.** It concerns 806 of 10,208 non-empty date answers. |

## Changes

- 4 December 2026, before any computation. The counts in "Reasons" had been taken from every line of the answer
  files, of every node, and the asymmetry of `difflib` from random pairs of texts of different documents. They have
  been redone on the answers used here, read as the report reads them, and on the pairs the measure compares. The
  comparisons have been written as they are in the v4 report and in `single_vs_fixed.py`. No choice of the measure
  changed.
- 4 December 2026, before any computation, second check against the files. The gemma document e2f2a9ad, complete only
  in single, had been counted although no comparison uses it; the counts have been redone without it (dates 10,208,
  amounts 34,291, text pairs 8,590; 806, 164 and 0.154 do not change). The 806 dates are now described in full. Clef
  gives 5 sections and "none", not 6 sections; its rounded probabilities are divided by their sum. The normalization
  and ROUGE-L are described as the code does them. No choice of the measure changed.

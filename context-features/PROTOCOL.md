# How much of the dependence on the input a feature of the input keeps

Protocol written on 14 December 2026, before any script and before any number of this analysis was computed.
Model-free, exploratory, no test. Status: **approved on 14 December 2026 with the additions in "Changes"; step 1
(controls and count) and step 2 (measures) done the same day. The heading feature was not developed
("Changes", item 11).**

## Question

`multi-input-test/` measures how much the answer Y of an agent depends on the text X it receives:
I(Y;X), over the different texts split gave the agent in the 10 repetitions of benchmark 3, each weighted by p(x).
This analysis asks how much of that dependence is kept when X is replaced by a deterministic feature f(X). The first
feature is coverage: whether the text the agent receives satisfies the coverage criterion of the paper (Section 3.2)
for the annotated value of the field.

For every annotated report × field pair: I(Y;X), I(Y;f(X)), and their difference. Since f is a function of X, the
data processing inequality gives I(Y;f(X)) ≤ I(Y;X) on the same joint distribution; the difference is the part of the
dependence on the text that coverage does not carry.

What this analysis does not say: the difference is not an effect of coverage. Texts that cover the value differ from
those that do not in other ways too (length, lines around the value, other values), and coverage is not assigned at
random. I(Y;f(X)) is a description of how the answers are spread across the two classes of texts observed.

## Data (read only)

Main, the three runs with the calls in random order (`multi-input-test/results/`):

| Run | Agent | Model | Reports | Texts | Reports with one text | Answers |
|---|---|---|---|---|---|---|
| `gemma4-31b-cloud-random` | people | gemma | 107 | 260 | 43 | 2,600 |
| `haiku-5.5-cloud-random` | people | Haiku | 108 | 666 | 5 | 6,660 |
| `haiku-5.5-cloud-finances-random` | finances | Haiku | 108 | 877 | 1 | 8,770 |

(Counts from `contexts.json` and `answers.jsonl` of each run.)

Secondary, to be decided (see "Open points"): `haiku-5.5-cloud` (people, Haiku, 5 December 2026, calls not in random
order; the same texts and weights as `haiku-5.5-cloud-random`).

Also read: `benchmark-3/results/run_2026-12-01_12-17-56/` (the answers of split, to rebuild the texts),
`benchmark-1-2/data/test.csv` (the annotations), `benchmark-1-2/fields.yml`,
`benchmark-1-2/utilities/section.py`. Nothing is written outside `context-features/`.

## Contexts X

1. X is the text the agent received, exactly: `run_multi.agent_text` applied to the answer of split, i.e. the section
   of the agent then the section `identity`, each with its heading (`PEOPLE:` or `FINANCES:`, `IDENTITY:`), an empty
   section as `(nothing)`.
2. The contexts and their weights are those of `contexts.json` (`ctx`, `reps`, `weight` = repetitions / 10). They are
   not regrouped: two contexts with the same coverage stay two values of X.
3. Control: `run_multi.build_contexts` (with the check against `section.py`) rebuilt from the answers of split of
   1 December 2026 must be equal to the saved `contexts.json` of each run; and for every context `agent_text` of its
   message must be equal to the text `section.py` gives. Otherwise the script stops.

## Answers Y

The 10 answers of each context from `answers.jsonl`, each field normalized with `run.value` as in the benchmark and in
`multi-input-test/` (lists as the sorted set of their items). Every context must have its 10 answers, as in the
reports of the runs (all complete); otherwise the script stops.

## Feature f(X): coverage

The criterion of the paper, Section 3.2, as written in `benchmark-3/empties_fixed.py` and `benchmark-4/empties.py`:
the text and every annotated value are reduced to their words (lower case, `\w+`), and a value is found when its words
appear, in order and adjacent, among the words of the text. Single-value fields: covered when any annotated value is
found; list fields: when all of them are. Annotated values are the labels of `test.csv` of the field whose words are
not empty.

- f(x) is computed on the text the agent received (point 1 of "Contexts X"), headings included.
- **Not annotated is not absent.** A pair with no annotated value has no f: it is left out of the measures and only
  counted in the denominators. It is never treated as "not covered".
- Long-text fields: none in people or finances, so all 7 fields of people and all 6 of finances are used.

Controls of the criterion:

1. Reproduction: the same criterion function, applied to the texts of split_fixed of benchmark 3 (the repetition
   `base_rep` of every report, the sections of every agent as `empties_fixed.py` builds them, all 26 short fields),
   must give again the class counts of `benchmark-3/empties_fixed_out.txt`: gemma covered 1,584, missed 102,
   unlabelled 1,096; Haiku 1,593, 114, 1,101. Otherwise the script stops.
2. Headings: f on the received text (with headings) against f on the two sections joined by a new line, as
   `empties_fixed.py` does. Every context where the two differ is listed; they are expected to be none or very few.

## Preliminary count (before any information measure)

The script has a mode that writes only the counts, `--count`, run first. For each run:

- reports; report × field pairs; annotated pairs; not annotated pairs (left out);
- annotated pairs with one context only (I(Y;X) = 0 by construction);
- annotated pairs with more than one context, split into: f constant covered, f constant not covered, **f variable**;
- for the pairs with f variable: number of contexts, weight of the covered class p(f = covered), per field.

These counts are reported to the reviewer before the measures. If very few pairs have f variable, the measures are
still computed but the report says that on the constant pairs I(Y;f(X)) is zero by construction and that the
question can be answered only on the variable ones.

## Measures

For every annotated pair with more than one context, with the contexts x, their weights p(x) and the empirical
distribution P̂(y|x) of the 10 answers:

- **I(Y;X)** = H(Y) − Σ_x p(x) H(Y|X=x), plug-in entropies (no Miller-Madow correction), H(Y) of the mixture
  Σ_x p(x) P̂(y|x): the function `decomposition` of `run_multi.py`, unchanged.
- **I(Y;f(X))** = H(Y) − Σ_c p(c) H(Y|f=c), with p(c) = Σ_{x: f(x)=c} p(x) and
  P̂(y|c) = Σ_{x: f(x)=c} p(x) P̂(y|x) / p(c). The contexts of a class are aggregated with their weights, not by pooling
  their answers (pooling would give every context the same weight, since all have 10 answers). Computed by calling
  `decomposition` on the classes with the aggregated distributions.
- **Difference** Δ = I(Y;X) − I(Y;f(X)).
- **H(f)** = entropy of (p(covered), p(not covered)): I(Y;f(X)) cannot exceed it; reported beside it.
- **Inequality**: I(Y;f(X)) ≤ I(Y;X) + 1e-12 checked on every pair and on every shuffle; one violation stops the
  script.

Plug-in I is biased upward with 10 answers per context, more for the finer partition (X has more classes than f), so
part of Δ comes from the bias. The shuffles below measure that part on the same pairs.

## Shuffle control

For every pair, 1,000 shuffles, seed 20261214 (one stream, pairs in the order run, report, field): the 10 × k answers of
the pair are shuffled among its k original contexts, in groups of 10, the weights p(x) unchanged; on the same
permutation the script computes I(Y;X) and I(Y;f(X)) (f is a property of the context, so it does not move). As in
`run_multi.shuffled_mi`. For each pair: mean of the shuffles for both quantities and for Δ, and the share of shuffles
at least as large as the real value (descriptive, no test). Expected by construction: shuffled I(Y;f(X)) is not
negative and not above shuffled I(Y;X).

## Reports

Separately for every run and for the three strata of annotated pairs with more than one context: f variable,
f constant covered, f constant not covered. On the constant strata I(Y;f(X)) = 0 by construction and Δ = I(Y;X): they
are shown to say how much of the dependence on the text lies where coverage does not change, not as a result on f.

- Pooled over the pairs of the stratum: mean I(Y;X), mean I(Y;f(X)), mean Δ, the same with the shuffles, and the
  share Σ I(Y;f(X)) / Σ I(Y;X).
- Per report (mean over its pairs in the stratum), then mean over the reports with the 95% bootstrap interval of
  `run.bootstrap` (4,000 resamples, seed 0). No test.
- Per field: number of pairs and the same means.
- The list of the pairs with f variable: report, field, contexts, p(covered), I(Y;X), I(Y;f(X)), shuffled means.
- Denominators of the preliminary count at the top of every section.

## Controls of reproduction

1. Before measuring, the script rebuilds the `report.md` of each run used (for `haiku-5.5-cloud`, if used,
   `report-threshold.md`) by calling `run_multi.write_report` read-only with the write kept in memory, and requires it
   byte-identical to the saved one. This also reproduces I(Y;X), the shuffles of the original test (seed 0) and its
   self-test.
2. For every report × field of each run (annotated or not), I(Y;X) computed by this script must equal the per-field
   value of `run_multi.measures` (tolerance 1e-12).
3. The criterion control of "Feature f(X)", point 1.

## Unit tests (`test_features.py`, no data)

- f constant: I(Y;f(X)) = 0. f equal to X (every context its own class): I(Y;f(X)) = I(Y;X).
- Answers fixed by f (covered contexts always A, the others always B): I(Y;f(X)) = I(Y;X) = H(f).
- Aggregation with weights: two contexts in one class with weights 0.3 and 0.1 and different answers; P̂(y|c) checked
  by hand, and different from pooling the answers.
- Inequality on 1,000 random cases (random k, weights, answers, f).
- Shuffle: group sizes, weights and multiset of answers kept; f not moved; the same permutation used for both measures.
- Criterion: case and punctuation ignored; word boundaries (`12` not found in `123`); single value with any value
  found, list only with all; a pair with no annotated value gives no f, not "not covered".

## Integrity and repeatability

- md5 of every input file (the four `results/` folders of `multi-input-test/`, the files of benchmark 3 read, `test.csv`,
  `fields.yml`, `section.py`, `run.py`, `run_multi.py`) before and after the run, written in the output; any change
  stops the script with an error.
- No file is written outside `context-features/`; `run_multi.write_report` writes only in memory.
- The script is run twice; the two outputs must be byte-identical.

## A second feature: the headings of the financial years (feasibility only, not adopted)

For finances, the amounts of the current and previous year are often both in the text; what may matter is whether
the text also carries the column headings that say which year each column is (notes, section 26: one swap of years
confirmed in benchmark 4, one where the OCR reads "Last Year This Year" as "Lat t Year Th..year").

What makes a criterion hard to make reliable and verifiable:

- the `identity` section, in every context, often holds "for the year ended ...", so a search for year words finds it
  in every text;
- years appear in prose and in dates as well as in headings;
- the OCR breaks headings, and in column layouts the heading may be many lines away from the amounts;
- "heading present" is not "heading tied to these amounts": the coverage criterion has the same limit (Section 3.2),
  but here the tie is the whole point.

Feasibility step proposed, model-free, only after the review: a script lists, for the finances contexts of the pairs
with both amounts of an item covered, the candidate heading lines (two years `19xx`/`20xx` on one line, or
"this year", "last year", "current year", "prior year", "previous year"), outside the `identity` section; a sample of
contexts, drawn with a fixed seed, is read by hand and classified in a CSV (heading present and tied to the amounts,
present and not tied, absent). The criterion is adopted only if we agree, on that sample, that the rule and the
reading coincide well enough; the threshold is to be fixed before the reading. No information measure is computed with
this feature until then.

## Files (planned)

`PROTOCOL.md` (this file, with a section "Changes" and the record of the run), `features.py` (criterion and
measures), `context_features.py` (`--count` and the full run), `test_features.py`, `out_count.txt`, `out.txt`,
`report.md`.

## Open points for the review

1. Whether to add the run of 5 December 2026 (`haiku-5.5-cloud`) as a secondary row: the same texts as the random
   replica, so a repeat of the measure on other answers.
2. Whether the bootstrap interval over the reports is enough, or the analysis stays at the pooled description only.
3. The threshold of agreement for the heading feature, before the sample is read.

## Changes

14 December 2026, after the review of this protocol (approved with these additions, before any script):

1. **Run of 5 December 2026**: included as a secondary sensitivity analysis: the same contexts and weights, other
   answers. It is not an independent replica of the contexts, and its results are never pooled with those of the three
   main runs.
2. **Bootstrap**: kept, resampling the reports and keeping the pairing of the two measures (I(Y;X) and I(Y;f(X)) of a
   report are resampled together). The intervals are descriptive; no new test. Every group reports the number of
   reports actually used, above all where the pairs with f variable are few.
3. **Headings of the financial years**: the rule is adopted only if, against the reading by hand, its sensitivity and
   its specificity are both at least 90% (not the overall agreement, which can be high when one class is much more
   frequent). The reading by hand decides whether a heading can actually be tied to the amounts of the field examined,
   not only whether it is in the text, and is done without seeing the answers of the models. If the sample does not
   hold enough positive and negative cases, the feature is not adopted. The analysis stays suspended.
4. **Aggregation**: `decomposition()` of `run_multi.py` receives groups of answers, not distributions. The classes of f
   are therefore measured with `plugin()` on the weighted distributions (`features.mi_dists`, the same arithmetic as
   `decomposition`), with no rounding and no resampling of the distributions. The point "Computed by calling
   `decomposition` on the classes" of "Measures" is replaced by this.
5. **Shuffle**: the shuffles give an empirical reference for the mutual information observed with no association
   between context and answer. They are not an exact measure of the bias of the estimator, and subtracting them does
   not give an unbiased estimate. The sentence "The shuffles below measure that part" of "Measures" is read in this
   sense.
6. **Two steps**: step 1, the controls and `--count`; step 2, the measures, only after the count has been examined.

14 December 2026, after the review of the count (step 2 approved, before the measures were computed):

7. **All four runs**, as planned, not only people with Haiku: the low variability of coverage is a result too.
8. **Where the observed I(Y;X) lies**: the overall report gives the share of the sum of I(Y;X) over the pairs with f
   constant and over those with f variable, with beside it the same share for the shuffles. The count alone does not
   say that in finances the dependence on the text lies almost all in the pairs with f constant: they are most of the
   pairs, but how much of I(Y;X) they hold has to be measured.
9. **Small groups**: the report gives the pairs and reports of every group; the groups with f variable of gemma (16
   pairs, 13 reports) and of finances (13 pairs, 10 reports) are read as description only.
10. **Files**: everything is in `out.txt` (controls, count, measures); no separate `report.md`.

After the measures (14 December 2026):

11. **Headings of the financial years, not developed**: the analysis is closed without the second feature. The choice
    comes from the scope of the paper, not from a measure of what the headings carry; the requirements of item 3 were
    never tested.

## Run, step 1 (14 December 2026)

Files: `features.py` (criterion and measures), `test_features.py` (12 tests), `context_features.py` (only `--count`;
without it the script refuses), output `out_count.txt`.

    python3 test_features.py                            # 12 tests, all ok
    python3 context_features.py --count > out_count.txt # about 3.5 minutes, no model

Controls, all passed (in `out_count.txt`):

- the criterion of `features.py` gives again the counts of `benchmark-3/empties_fixed_out.txt` (gemma 1,584 / 102 /
  1,096; Haiku 1,593 / 114 / 1,101);
- for the four runs, `contexts.json` rebuilt from the answers of split and `section.py` is equal to the saved one; the
  saved report (`report.md`, `report-threshold.md` for 5 December) rebuilt in memory is byte-identical; I(Y;X) of
  `features.py` equals that of `run_multi.measures` on every report × field (749, 756, 648, 756), difference 0;
- the headings change f in no context; every answer is present;
- md5 of the 76 files read the same before and after; nothing written outside this folder;
- two runs give a byte-identical `out_count.txt`.

A first run of the count was wrong for finances: the script built its texts with the section people, because the
agent of `run_multi` was left at the value of the last run checked (the 3,189 differences of the headings showed it).
Fixed before the output was kept: the count now sets the agent itself and stops if a text does not begin with the
section of the agent. The people counts did not change.

Count (annotated pairs with more than one context, by stratum; reports in brackets):

| Run | Annotated pairs | One context | f constant covered | f constant not covered | f variable |
|---|---|---|---|---|---|
| gemma, people | 404 | 152 (40) | 196 (62) | 40 (30) | 16 (13) |
| Haiku, people | 409 | 13 (3) | 291 (101) | 44 (32) | 61 (42) |
| Haiku, finances | 388 | 0 | 372 (87) | 3 (2) | 13 (10) |

The secondary run has the texts of `haiku-5.5-cloud-random`, so the same count.

## Run, step 2 (14 December 2026)

    python3 test_features.py                 # 13 tests (one added: the paired bootstrap), all ok
    python3 context_features.py > out.txt    # controls, count and measures; about 6 minutes, no model

Controls: those of step 1, all passed again; the inequality I(Y;f(X)) ≤ I(Y;X) holds on every pair and every shuffle;
md5 of the 76 files read the same before and after; two runs give a byte-identical `out.txt`; `--count` still gives
`out_count.txt` byte-identical. A first `out.txt` printed the share kept of two finances fields with I(Y;X) = 0 up to
rounding as 0.0% and 100.0%; the share is now left empty when the sum of I(Y;X) is zero up to rounding (the only
change of the output).

Results (`out.txt`; annotated pairs with more than one context; shuffle reference in brackets):

| Run | Share kept, pairs with f variable | Share kept, all pairs | Share of I(Y;X) in the pairs with f variable |
|---|---|---|---|
| gemma, people (16 pairs, 13 reports) | 89.7% (44.6%) | 18.5% (8.2%) | 20.6% (18.4%) |
| Haiku, people (61 pairs, 42 reports) | 34.9% (16.3%) | 12.9% (6.1%) | 37.0% (37.1%) |
| Haiku, finances (13 pairs, 10 reports) | 21.1% (13.4%) | 2.4% (1.7%) | 11.2% (12.5%) |
| Haiku, people, 5 December (secondary) | 36.6% (17.2%) | 12.5% (6.3%) | 34.2% (36.7%) |

Share kept = sum I(Y;f(X)) / sum I(Y;X). In finances the pairs with f constant covered hold 87.7% of the observed
I(Y;X) (shuffle reference 84.7%). In every run the share of I(Y;X) of each group differs by at most 3.0 percentage
points from the share of the shuffle reference of the same group. On the pairs with f variable, Δ per report has a 95% bootstrap interval above zero in all
four runs (gemma 0.031 [0.008, 0.063], 13 reports). The groups of gemma and finances are small (item 9 of "Changes").

## Published copy

This folder is a copy of `context-features/` of the working project, with the folder names of the paper
(`benchmark-1-2/`, `benchmark-3/`, `benchmark-4/`, `benchmark-4-val/`); the md5 snapshot of the files read also skips
the locks the scripts make at every start. Run here on 14 December 2026: 13 unit tests passed; two runs of
`context_features.py --count` and two of `context_features.py` gave byte-identical files (about 3.5 and 5 minutes).
Against the working project, `out_count.txt` and `out.txt` differ in two lines only: the md5 of the list of the files read (computed on
their paths, which carry the folder names) and the name of the folder of `empties_fixed_out.txt`.

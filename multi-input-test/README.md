# One agent on every input split gave it

Written on 5 December 2026, before the run, after a review of the paper.

In benchmark 3 (`benchmark-3/`) the own instability of an agent is measured on one answer of split only, that of
the lowest repetition (`split_fixed`). Over the 10 repetitions of the graph split gives the agent several different
texts, so the measure could depend on the text chosen. This test runs the agent `people` 10 times on every different
text it received in the 10 repetitions of the graph of 1 December 2026, and compares the measure on one text with the
measure on all of them.

## What is run

- Agent `people`, Haiku, all the 108 reports. Prompt, schema, settings and graph of `split_fixed` of benchmark 3: the
  script builds the graph as `run_v4.py` built it and stops if it differs from the one kept in the results of
  1 December 2026.
- The text the agent receives is the one `benchmark-1-2/utilities/section.py` builds from the answer of split:
  the section `people`, then the section `identity`. Two repetitions of the graph with the same two sections give the
  agent the same text. Haiku: 666 different texts (5 reports always receive the same one), 6,660 runs. gemma: 260 texts
  (43 reports with one only), 2,600 runs.
- Every text gets a weight p(x): the share of the 10 repetitions of the graph that gave it.

## What is measured, for every report and field of `people` (mean over the 7 fields)

- **Own instability, current method**: entropy of the 10 answers on the text used by `split_fixed` (Miller-Madow, as
  the benchmark).
- **Own instability, all inputs**: the mean of the entropies on every text, weighted by p(x).
- **Dependence on the input**, I(Y;X) = H(Y) − Σ p(x) H(Y|X=x), with H(Y) the entropy of the mixture of the answers
  weighted by p(x); plug-in entropies, so I(Y;X) is never negative. Beside it, the received instability as the current
  method gives it: H(Y) minus the entropy on the text of `split_fixed`.
- **Shuffled**: I(Y;X) with the answers of a report shuffled at random among its texts, in groups of 10, 1,000 times
  (seed 0). It shows how much I(Y;X) is found by chance with 10 answers per text. Shuffling the answers already
  collected replaces the proposal of the review (fake groups drawn from many answers on one text), which would have
  needed as many runs again.
- **Empty or not**: I(Y;X) on whether the answer is empty, to see whether the input changes mainly the probability
  of answering; and the share of empty answers.
- **Same text on two days**: the own instability on the text of `split_fixed`, here and on 1 December 2026.

Comparisons: bootstrap 95% interval over the reports and exact sign test, as in the benchmark.

## Controls of the measure

`python3 run_multi.py --self-test` (no model): two inputs with a fixed and different answer on each give 1 bit, far
above the shuffles (p 0.001); weights 0.7 and 0.3 give H(0.7, 0.3) = 0.881 bits; with an input that does not matter
(4 inputs, the same distribution, 200 trials) p < 0.05 in 6 of 200; one input gives 0. They are written in the report
too.

## Checked before the run (5 December 2026)

A simulation with a fake a-graph, `simulation/fake_agraph.py` (no model: answers that depend on the text in two
fields and are random in one; 2% of the answers not valid, 0.5% errors of the service), run by `simulation/simulate.sh`
on a copy of the folder in a temporary directory: stopped with Ctrl+C, a line then cut by hand, resumed to the end.
Output in `simulation/simulate_out.txt`: 6,660 answers, none missing or counted twice; the fields that depend on the
text found (I(Y;X) above the shuffles in 102 of 103 reports), the random field at the level of the shuffles; the
report rebuilt with `--report-only` identical. The fake answers are random, so a rerun gives other numbers, not an
identical file. An earlier run of the same simulation, before the count of the missing answers was added, ended with
one answer missing and one report left out; its cause was not recorded. The report takes some minutes (the shuffles).

    cd simulation && bash simulate.sh > simulate_out.txt    # about 10 minutes, no model

## Commands

    agraph_test /usr/bin/python3 run_multi.py         # Haiku: the run, or its resume; then the report
    python3 run_multi.py --model gemma4-31b-cloud     # gemma, no key of Anthropic needed
    python3 run_multi.py --plan                       # the texts and the runs to do, no model
    python3 run_multi.py --self-test                  # the controls of the measure, no model
    python3 run_multi.py --report-only                # the report of the answers saved so far
    python3 run_multi.py --report-only --report-name report-threshold.md   # the same, in another file
    agraph_test /usr/bin/python3 run_multi.py --random-order --out haiku-5.5-cloud-random --compare haiku-5.5-cloud
                                                      # all the calls shuffled, new folder, compared with 5 December

Results in `results/<model>/`: `contexts.json`, `answers.jsonl`, `fails.csv`, `observability.log`, `run.log`,
`kept/`, `report.md`.

## Result of 5 December 2026 (Haiku)

Run 13:36–14:20, 6,660 runs, no failure; 1.72 $ from the tokens in `observability.log`. Report in
`results/haiku-5.5-cloud/report.md`. On the mean over the 108 reports the current method and all inputs agree
(0.132 against 0.135 bits, 95% CI of the difference −0.024 to 0.019); on a single report they do not (largest minus
smallest own instability among the texts of a report: 0.394 bits on average). The input matters: I(Y;X) 0.251 bits
against 0.060 with the answers shuffled. The same text on two days: 0.168 on 1 December, 0.132 here.


## Precision threshold

Written on 7 December 2026, after a second review, before the replica with the calls in random order.

How close must the current method (one text) be to all inputs for the paper to hold? The smallest difference of Haiku
that the paper reads as a result and that rests on the measure on one text is split_fixed against the single node in
benchmark 3: 0.166 against 0.123 bits, difference 0.044, 95% CI [0.021, 0.068]
(`benchmark-3/single_vs_fixed.txt`). The error of the current method may be at most half of it: **0.022 bits**.
The criterion is on the mean, because the paper compares means over the 108 reports: the 95% CI of the mean of
(current method − all inputs) over all reports must lie within [−0.022, 0.022]. The report says whether it does
(`THRESHOLD` in `run_multi.py`), and gives beside it the mean absolute difference per report, |current − all inputs|,
as a description, with no threshold: the paper reads no difference on a single report.

Not used for the threshold: the difference of 0.036 bits between 1 and 5 December on the same text, which is a change
of the measure from one day to the other, not a result that uses the current method.

The threshold was fixed after the run of 5 December 2026 had been seen. On that run the criterion is not passed: CI
[−0.024, 0.019]. It applies to the replica with the calls in random order. The report of 5 December with the threshold
and the mean absolute difference is `results/haiku-5.5-cloud/report-threshold.md`, written with
`--report-only --report-name report-threshold.md`; `report.md` is kept as it was.

## Replica in random order, 7 December 2026

The second review noted that in the run of 5 December the jobs go report after report, text after text, with 4 calls
at a time: the 10 calls on one text run seconds apart, so the text and the moment of the call are confounded. The
replica runs the same 6,660 calls (same texts, weights, graph and model) with all the calls shuffled, seed 1
(`--random-order`, `ORDER_SEED` in `run_multi.py`), in a new folder; the folder of 5 December is not touched. Every
answer now also keeps its position in the order and the time its call started, and the report says how far apart the
10 calls on one text ran and compares the run with that of 5 December, report by report (`--compare`).

Checked before the run with the fake a-graph, `simulation/simulate_random.sh` (output `simulation/simulate_random_out.txt`,
about 10 minutes, no model): the report of 5 December rebuilt with the script of 7 December identical to
`report-threshold.md`; the run stopped with Ctrl+C and a last line cut by hand; a resume without `--random-order`
refused; the resume to the end with no answer counted twice (one answer missing: three answers not valid in a row on
the same call, abandoned as the script does); the saved positions equal to the order rebuilt independently; the report
rebuilt with `--report-only` identical.

    agraph_test /usr/bin/python3 run_multi.py --random-order --out haiku-5.5-cloud-random --compare haiku-5.5-cloud

Run 13:15–14:07, 6,660 runs, no failure; 1.73 $ from the tokens in `observability.log`. Input tokens 10,504,770, the
same as on 5 December. Report in `results/haiku-5.5-cloud-random/report.md`.

- The calls on one text were spread: 42.5 minutes on average between the first and the last of the 10 (shortest
  18.0), in a run of 51.9 minutes.
- The input matters with the calls shuffled too: I(Y;X) 0.235 bits against 0.059 with the answers shuffled (94/1
  reports).
- Current method against all inputs, mean over the 108 reports: 0.154 against 0.150, difference 0.003, 95% CI
  [−0.019, 0.028], reports 43/46, p 0.83 (on 5 December 32/58, p 0.008).
- Precision threshold not passed: the CI goes beyond 0.022 on the upper side (on 5 December on the lower side). On
  both runs the error of the mean is about ±0.025 bits.
- Mean absolute difference per report 0.078 bits (108 reports), 0.082 on the 103 with more than one text.
- Against 5 December, same texts: own instability on all inputs 0.150 against 0.135 (CI [0.004, 0.026]); I(Y;X) 0.235
  against 0.251 (CI [−0.029, −0.003]).

## gemma, random order, 7 December 2026

The same test on gemma, with the calls in random order from the start (no run in the order of 5 December: the replica
of Haiku already compares the two orders).

    python3 run_multi.py --model gemma4-31b-cloud --random-order --out gemma4-31b-cloud-random

Run 16:53–17:05, 2,600 runs on 107 reports (one report of benchmark 3 is missing for gemma), no failure. Tokens in
`observability.log`: 0.26 $, a lower bound, because Ollama does not count the cached tokens. Report in
`results/gemma4-31b-cloud-random/report.md`.

- The calls on one text were spread: 9.2 minutes on average between the first and the last of the 10 (shortest 5.0),
  in a run of 11.1 minutes.
- The input matters, less than with Haiku: I(Y;X) 0.093 bits against 0.016 with the answers shuffled (44/4 reports),
  on the 64 reports with more than one text.
- Current method against all inputs, mean over the 107 reports: 0.059 against 0.068, difference −0.009, 95% CI
  [−0.018, 0.000], reports 22/22, p 1.
- Precision threshold passed (the CI lies within ±0.022). The threshold comes from Haiku; with the same rule on gemma,
  half of its difference split_fixed against single node (0.038, `benchmark-3/single_vs_fixed.txt`) is 0.019, and
  the CI lies within it too.
- Mean absolute difference per report 0.022 bits (107 reports), 0.037 on the 64 with more than one text.
- The same text on two days: split_fixed of 1 December 0.065, this test 0.059 (CI [−0.007, 0.019], p 0.21).

## finances, Haiku, random order, 7 December 2026

The agent `finances` of benchmark 3, which receives the sections finances and identity of split (`--agent finances`,
checked on the graph kept in the results of 1 December 2026). 877 different texts, 8,770 runs; one report always
receives the same text. Checked before the run with the fake a-graph, `simulation/simulate_finances.sh` (output
`simulation/simulate_finances_out.txt`): the report of people of 5 December rebuilt identical; the graph of finances
equal to the one of benchmark 3; stop, refused resume with other options, resume to the end with 8,770 answers of
8,770; the fields of the fake that depend on the text found, the random one near zero; the report rebuilt identical.

    agraph_test /usr/bin/python3 run_multi.py --agent finances --random-order --out haiku-5.5-cloud-finances-random

Run 19:10–20:14, 8,770 runs, no failure; 1.93 $ from the tokens in `observability.log`. Report in
`results/haiku-5.5-cloud-finances-random/report.md`.

- The calls on one text were spread: 51.9 minutes on average between the first and the last of the 10 (shortest
  23.4), in a run of 63.1 minutes.
- The input matters: I(Y;X) 0.198 bits against 0.040 with the answers shuffled (60/0 reports), on the 107 reports
  with more than one text.
- Current method against all inputs, mean over the 108 reports: 0.064 against 0.074, difference −0.011, 95% CI
  [−0.034, 0.015]; the current method is lower in 43 reports and higher in 14 (equal in 51), p 0.00015. With
  people in random order there was no such direction (43/46).
- Precision threshold not passed: the CI goes beyond −0.022.
- Mean absolute difference per report 0.066 bits (108 reports), 0.067 on the 107 with more than one text.
- Received by the current method 0.214 against I(Y;X) 0.198 (43/14 reports, p 0.00015): measured on one text, the
  own instability of finances tends to be lower, and the received one higher, than over all texts. In benchmark 3 the
  instability finances receives from split is 0.194 bits (`benchmark-3/results/run_2026-12-01_12-17-56/report/`).
- For the comparison in §6.3, the signed row keeps negative values of the difference between the mixture entropy
  and the reference entropy before averaging. It gives 0.208 against 0.198 bits, a difference of 0.010 bits
  (95% CI [−0.014, 0.031]) across the 107 reports with more than one text.
- The same text on two days: split_fixed of 1 December 0.072, this test 0.064 (CI [−0.013, 0.035], p 1).

## The text of reference, 10 December 2026

Written on 10 December 2026, after a third review, before `reference_text.py` was run. Model-free: it reads only the
answers saved in `results/`.

The current method measures the own instability on one text: that of the repetition of the graph used by
split_fixed, which is repetition 1 in every report of all four runs (`base_rep` in `contexts.json`). The reviewer
asks whether the precision of the method depends on this choice. On gemma the CI of current − all inputs lies within
±0.022 on all 107 reports ([−0.018, 0.000]) but not on the 64 with more than one text ([−0.031, 0.001]).

`reference_text.py` repeats the comparison current method against all inputs with another text of reference, chosen
among those already observed, on the four runs (`gemma4-31b-cloud-random`, `haiku-5.5-cloud`,
`haiku-5.5-cloud-random`, `haiku-5.5-cloud-finances-random`). All inputs does not change.

1. Control: with repetition 1 the script must give again, row by row, the two rows "all reports" and "reports with
   more than one text" of the `report.md` of each run, or it stops.
2. Every repetition as reference: the text of repetition r of the graph, the same r for every report, for r from 1 to
   10. These are the ten choices split_fixed could have made. For each: mean of current and of all inputs, mean of
   the difference with the 95% CI (bootstrap as in the reports, 4,000 resamples, seed 0), reports above and below,
   sign test, mean absolute difference per report; on all reports and on those with more than one text; and whether
   the CI on all reports lies within ±0.022 (the threshold of the section "Precision threshold").
3. A repetition at random for every report, independently, 1,000 times, seed 20261210 (a text has the probability
   p(x) of being chosen). For all reports and those with more than one text: the 2.5%, 50% and 97.5% quantiles and the
   extremes of the mean difference, and the share of draws whose CI lies within ±0.022.

What follows by construction: the mean over r of the current method is, in every report, all inputs (its weights are
the shares of the 10 repetitions). So the mean of the ten differences of point 2 is zero, and the question is how far
one choice of reference lands from it, not whether the method is biased.

    python3 reference_text.py > reference_text_out.txt

Result of 10 December 2026 in `reference_text_out.txt` (about two minutes; two runs identical). The control passes on
all four runs.

- gemma, people: with every one of the ten repetitions as reference the CI on all 107 reports lies within ±0.022;
  the mean difference goes from −0.009 (repetition 1, the one used) to 0.006. With a repetition at random for every
  report, 995 draws of 1,000 lie within the threshold, and 95% of the mean differences are between −0.008 and 0.009.
  On the 64 reports with more than one text, the CI goes beyond ±0.022 with 3 references of 10 (repetitions 1, 9 and
  10) and in 28% of the random draws.
- Haiku, people (both runs): no reference lies within the threshold, repetition 1 included; at random, 3.8% and 1.0%
  of the draws. The mean differences are small (95% of the draws between −0.023 and 0.025), but the CIs are 0.041 to
  0.058 bits wide, about as wide as the window of ±0.022 (0.044) or wider: on Haiku the method is not precise enough
  for this threshold with any reference.
- Haiku, finances: no reference lies within the threshold (with repetition 9 the CI starts at −0.0222, shown as
  −0.022); at random, 7.7% of the draws. With every reference the current method is lower than all inputs in more
  reports than it is higher (from 25/32 to 14/43), so the asymmetry seen with repetition 1 (section "finances") is
  not specific to it, while the mean of the ten differences is zero.

So the choice of repetition 1 does not decide the conclusion on the mean: with gemma the threshold is passed with
every reference, with Haiku with none. On gemma, repetition 1 gives the largest difference in absolute value among the
ten references: −0.009 on all reports (the others from −0.007 to 0.006) and −0.014 on the 64 with more than one
text (the others from −0.011 to 0.010).

## Published copy

The work was done in a folder where benchmarks 1–2 and 3 were called `realkie-containment/` and `benchmark-v4/`; here
they are `benchmark-1-2/` and `benchmark-3/`, and the names were replaced in the code, the graph and this README,
never in `results/`. In `run_multi.py` two more lines changed: the graph kept in the results of benchmark 3 still holds
the old names, so it is read under its old folder and renamed before the comparison. `check_kept.py`, in the parent
folder, lists `run_multi.py` as different for this reason. The report rebuilt here with `--report-only` is identical
to the one of the run.

The runs of 7 December 2026 (`results/haiku-5.5-cloud-random/`, `results/gemma4-31b-cloud-random/`,
`results/haiku-5.5-cloud-finances-random/`) kept the script as it was when each started: the options were added during
the day (`--random-order`, `--out`, `--compare` before the replica; `--agent` before the run of finances), so their
kept `run_multi.py` differs from the published one also in those additions. With `--report-only` and the options of
each run, the current script reproduces the saved reports, including the signed comparison added to the finances
report for §6.3.

## Limits

- One benchmark: `people` with Haiku and gemma, `finances` with Haiku only (7 December 2026).
- p(x) comes from 10 repetitions of the graph: a text seen once has weight 0.1, and texts split never gave are not
  in the measure.
- The answers here are of another day than the graph of 1 December 2026: the comparison between the two methods uses
  only the answers of this test; the graph enters only through the texts and their weights.

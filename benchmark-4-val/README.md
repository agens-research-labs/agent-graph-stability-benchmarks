# Single node against graph A on the validation partition

Written 10 December 2026, after a third review, before the run. Haiku was added the same day, before any run: the
review proposed gemma only, and benchmark 4 compared both models.

## Question

On the 108 reports of the test partition, with gemma, graph A of benchmark 4 (`benchmark-4/`, the graph of the keyword
rules) is more stable than the single node (mean entropy of the 26 short fields 0.089 against 0.048 bits, CI of the
difference [0.025, 0.057]) and leaves more values empty (33.2% against 25.9%). With Haiku the same comparison is in
`benchmark-4/results/run_2026-12-04_14-18-03/report/haiku-5.5-cloud.md`. The keyword rules were corrected by
reading those same reports. `rules-unseen/` showed that the rules cover the labelled values of val as well as those of
test (93.8% of the labelled pairs with graph A). Its question was coverage; this run asks the question of the
benchmark: on reports never used to write the rules, are a lower entropy and more empty values still found together?

## Protocol, fixed before the run

- **Reports.** All 108 reports of `rules-unseen/data/val.csv` (md5 `25bd41cb33da365bf369541365c1206a`); none is in
  the test partition (checked by the script).
- **Graphs.** The graphs of each model in benchmark 4, unchanged: `single.yml` and `rules.yml` kept with the run of
  4 December 2026 (`benchmark-4/results/run_2026-12-04_14-18-03/kept/rules-graph/graphs/<model>/`, whose files keep the folder names of
  the run). a-graph runs in the kept folder `kept/rules-graph/`, so the kept utilities (`clean.py`, `rules.py`, `aggregate.py`) are used.
  The script checks that after the documented metadata edits, the kept graphs match those of `benchmark-4/graphs/` (byte for byte in the run; in this
  published copy, after the old folder names of the kept graphs are replaced by the new ones), that every file their
  utilities name exists in the kept folder, and that `a-graph --check` passes. Graph B is not run: the review asks
  about single and A.
- **Models.** gemma4-31b-cloud on Ollama, then Haiku 5.5 on Anthropic, each with the settings in its kept graphs.
  A stop, a fatal error or an outage during gemma does not let Haiku start.
- **Prompts.** Those of benchmark 4, unchanged, so that the results can be compared with the test partition. Their
  limits with respect to the prompting guides are declared in `benchmark-4/README.md` and hold here too.
- **Repetitions and order.** 10 repetitions of each configuration on each report: 2,160 runs of a-graph (1,080 of the
  single node, 1,080 of graph A), 3 attempts per run as in the benchmark, 4 runs at a time. The calls of the two
  configurations alternate: the 1,080 pairs (report, repetition) are shuffled with seed 20261210, and each pair gives
  two runs one after the other, single and graph A, in an order drawn with the same generator. So a change of the
  service during the run affects both configurations in the same way. In benchmark 4 the single node ran first and
  graph A after it. The order is the same for both models.
- **Measures**, on the reports with all 10 repetitions valid in both configurations, with the code of benchmark 4
  (`run.py` of the benchmark: values normalised with `run.value`, entropy with the Miller-Madow correction, text
  dispersion 1 − ROUGE-L, bootstrap 95% interval over the reports with 4,000 resamples, exact sign test):
  1. single against A, as in the report of benchmark 4: mean entropy of the 26 short fields (the main measure), of the
     short fields of each of the five groups, and the dispersion of the two long texts; Holm over these 8 comparisons;
  2. empty values: share of the values left empty, 26 short fields and the 7 fields of people, per configuration;
  3. the classes of `benchmark-4/empties.py`, with the labels of val: every report × short field is covered (the
     labelled value is in the lines the agent of graph A receives), missed (labelled, not in those lines) or unlabelled;
     for each class the empty values and the mean entropy of both configurations, the share of the difference of
     entropy that comes from it, and the comparison per report on the covered pairs only;
  4. beside each number of 1–3, the same number on the test partition (benchmark 4, the same model).
  Each model has its own report; the two models are not compared with each other.
- **What answers the question.** The entropy is lower in graph A when the CI of the main measure (single minus A) is
  above 0; the empty values are higher in A when their share in A is higher than in the single node. Both are reported;
  neither is a threshold for the other.
- **Controls of the code.** Before counting val, the same code runs on the saved answers of benchmark 4 (the same
  model, single and rules) and must give again, row by row, the 8 rows of graph A in the table "Single node against
  the graphs" of `benchmark-4/results/run_2026-12-04_14-18-03/report/<model>.md` (all columns but Holm, which there was
  over 21 comparisons), the rows single and rules of its table "Empty values", and the block "single vs rules" of the
  model in `benchmark-4/empties_out.txt`; otherwise the script stops.
- **Also recorded.** For every run the time it started and its place in the order, so the report gives how far apart
  in time the two runs of a pair started; the tokens of every run in the log of a-graph, with the cost.

What it does not show: graph B not run; the reports of val are other charities of the same dataset, with
the same OCR and the same labels, not another kind of document.

## Cost

From the tokens of benchmark 4 on the test partition, corrected for the length of val (9.4% more text for the single
node, 6.2% more in the lines the agents of graph A read):

- gemma: between 1.1 and 3.6 dollars. The lower bound counts the input tokens as Ollama records them, without those
  already in its cache; the upper bound counts every call as the first one of its report and agent.
- Haiku: about 4.0 dollars (1.79 single, 2.21 graph A); Anthropic counts all the tokens.

About 40 minutes per model.

## Commands

```
cd benchmark-4-val
python3 run_val_rules.py --check                          # no model: graphs, utilities, val.csv, order, controls
agraph_test /usr/bin/python3 run_val_rules.py             # gemma, then Haiku; or resumes them where they stopped
python3 run_val_rules.py --model gemma4-31b-cloud         # one model only (gemma: no key of Anthropic needed)
python3 run_val_rules.py --report-only                    # no model: the controls, then report.md of each model
```

Output in `results/<model>/`: `answers.jsonl` (one line per run: report, configuration, repetition, place in
the order, start time, seconds, the answers of every node), `agraph.log` (the log of a-graph of every run, with the
tokens), `fails.csv`, `kept/` (this script and the version of a-graph at the first start: a resume with either
changed is refused), and `report.md`. Ctrl+C once: no new run starts; twice: the runs in progress are stopped. Running
it again resumes, also after a last line left incomplete.

## Run of 10 December 2026

Started by the user with `agraph_test /usr/bin/python3 run_val_rules.py`, a-graph 0.14.0, once, with no stop and no
resume:

- gemma: runs from 11:12 to 11:46, 2,160 answers, 4 failed attempts (the single node did not answer one JSON value
  in 3 attempts; all retried and answered), 1.04 dollars (a lower bound, see Cost);
- Haiku: runs from 11:48 to 12:31, 2,160 answers, no failed attempt, 3.85 dollars.

All 108 reports have the 10 repetitions valid in both configurations, for both models; the two runs of a pair started
at most 17 seconds apart (gemma) and 4 seconds apart (Haiku). The control of the code on the answers of benchmark 4
passed for both models. Results in `results/<model>/report.md`.

One change after the run, in the text of the report only: the first sentence named the test partition "benchmark 4,
gemma" also for Haiku, while its numbers were those of Haiku. The script now writes the model; the reports were
rebuilt with `--report-only`. The report of gemma is identical; the first report of Haiku, which differs in that word
alone, is kept as `results/haiku-5.5-cloud/report_first.md`. The copy of the script in `results/<model>/kept/` is the
one that ran and differs from `run_val_rules.py` in that line alone.

## Simulation

`simulation/simulate.sh` runs a copy of the script with a fake a-graph (`simulation/fake_agraph.py`), which runs the
real input utilities of every node of the graph in the kept folder and answers with random values. Output in
`simulation/simulate_out.txt` (10 December 2026, both models, about 12 minutes; the first simulation, with gemma
only, before Haiku was added, is in `simulation/simulate_out_gemma_only.txt`):

- Ctrl+C stops it; after kill -9 and a half line at the end of `answers.jsonl` the line is taken away and the run
  resumes;
- at the end, for each model, 2,160 answers, one per report, configuration and repetition, none written twice; the two
  runs of every one of the 1,080 pairs are next to each other in the order; the failed attempts of the fake (an answer
  without a field, an error of the service) are retried;
- `--report-only` twice gives the same two `report.md`, and the control of the code on the answers of benchmark 4
  passes before each (gemma and Haiku); the numbers of the reports mean nothing (random answers);
- a resume with the script changed is refused;
- when the credit of Anthropic runs out, everything stops at the first failure (the 4 runs already started end, no
  answer saved); when the service is down, everything stops after 15 errors in a row (`run.SERVICE_OUTAGE`), no answer
  saved, and Haiku does not start.

`run_val_rules.py --check` (no model, about 90 seconds) passes: for each model after the documented metadata edits, the kept graphs match those of
`benchmark-4/graphs/`, the files of their utilities exist, `a-graph --check` passes and the control of the code on the
answers of benchmark 4 passes; 2,160 runs per model, with single first in 543 pairs of 1,080, the same order for both.

## Published copy

This folder is a copy of `rules-graph-val/` of the working project, with the folder names of the paper in the code and
in this README; the saved results (`results/`, with the reports, the logs and `kept/`) keep the names of the run. In the
script, besides the names, one check changes: the kept graphs hold the old names, so they are compared with
`benchmark-4/graphs/` after the folder names and the historical identity description are updated as documented in [provenance](../docs/provenance.md). The kept folder of benchmark 4 is read under
its old names (`kept/rules-graph/`, `kept/realkie-containment/`). `--check` and `--report-only` were run in this folder
on 10 December 2026: the controls pass and the two reports rebuilt differ from the saved ones in the folder names
alone (the reports in `results/` are the saved ones). The simulation was not run again in this folder; its output is that of the working project. Since the script
differs from the copy in `results/<model>/kept/`, a resume is refused: the run is complete.

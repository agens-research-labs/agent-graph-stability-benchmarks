# Windows of benchmark 3 on the validation partition

Written 10 December 2026, after a review.

## Question

In benchmark 3 each agent receives the lines split gives for its fields, plus a window of lines above and below,
fixed per model and field. On the test partition the windows raise the coverage of the labelled values of the 26 short
fields from 85.961% to 93.950% with gemma (+8.0 points) and from 86.462% to 92.970% with Haiku (+6.5 points)
(`split-variation/window_coverage.py` and `window_coverage_out.txt` of the reproduction package). The windows were
chosen on the test partition (`context-test/`). How much of that gain is found on reports that were not used to choose
them?

## Protocol, fixed before the run

- **Reports.** All 108 reports of `rules-unseen/data/val.csv` (md5 `25bd41cb33da365bf369541365c1206a`, see
  `rules-unseen/README.md`); none of them is in the test partition (checked by the script).
- **Node.** The node split of benchmark 3 unchanged, with gemma and Haiku: the graph kept with the run of 1 December
  2026 (`benchmark-3/results/run_2026-12-01_12-17-56/kept/`, whose files keep the folder names of the run) reduced to the node split. Its prompt (v4, line
  numbers), schema, model settings, input utilities (`clean.py`, `number_lines.py`) and output utility
  (`rebuild_windows.py` with the windows of the model) are those of the kept graph, and a-graph runs in the kept folder,
  so the kept files are used. The script checks all this before every run; `a-graph --check` does not check that the
  files of the utilities exist, so the script checks it itself.
- **Windows.** The kept files `windows/<model>.json`, one per model, unchanged whatever the results.
- **Repetitions.** 10 for each report and model: 2,160 runs of the node split, plus the attempts after a failure
  (3 attempts per run, as in benchmark 3). Order: the reports shuffled with seed 20261210, repetition by repetition.
- **Two texts from each answer.** Each answer of split is saved with its line numbers. The count builds from it, for
  each agent, the text with every window at 0 (only the lines split gives) and the text with the windows of the model;
  people and finances receive the identity section too, as in benchmark 3. The labels are used only by the count.
- **Measure.** Coverage of the 26 short fields with the criterion of `window_coverage.py`: a single-value field is
  covered when one of its labelled values is in the agent's text, a list field when all are (lower case, words only).
  Reports with all 10 repetitions valid. For each model: coverage without and with windows, difference in points,
  median lines per agent, reports with all repetitions, labelled pairs; per group and for each address field.
- **Control.** Before counting val.csv, the same count runs on the answers of split of benchmark 3 and must give again,
  line by line, the table of `window_coverage_out.txt`; otherwise the script stops. It passes (10 December 2026).

What it does not show: coverage is not extraction (the agents are not run); the windows remain chosen on the test
partition, and this run measures only how well they carry over.

## Commands

```
python3 run_val.py --check                                    # no model: graphs, utilities, val.csv (1,747 labelled pairs)
cd val-windows && agraph_test /usr/bin/python3 run_val.py     # both models (gemma needs no key), or resumes
python3 run_val.py --report-only                              # no model: the control, then out.txt
```

Output: `results/<model>/answers.jsonl` (one line per report and repetition: line numbers and sections),
`split.log` (the log of a-graph, with the tokens), `fails.csv`, and `out.txt`. Progress lines give the answers done,
those left, an estimate of the time and the failed attempts. Ctrl+C once: no new run starts; twice: the runs in
progress are stopped. Running it again resumes, also after a last line left incomplete.

Estimates from the 324 split calls of each model in `split-line-test/` (val.csv is 9% longer than test.csv): Haiku
about 1.9 dollars, gemma at least 0.7 dollars (Ollama does not count cached tokens, so this is a lower bound); about 10
minutes for gemma and 15 for Haiku with 4 runs at a time.

## Simulation

`simulation/simulate.sh` runs a copy of the script with a fake a-graph (`simulation/fake_agraph.py`), which runs the
real utilities of the graph and answers with random line numbers. Output in `simulation/simulate_out.txt`
(10 December 2026): Ctrl+C stops it; after kill -9 and a half line it resumes; at the end 1,080 answers per model, one
per report and repetition, none written twice; `--report-only` twice gives the same `out.txt`; a mixed-up session file
stops everything with no answer saved; when the credit of Anthropic runs out, everything stops at the first failure (the
4 runs already started end, no answer saved). The coverage in the simulation means nothing (random lines). In the simulation one
occurrence was covered without windows and not with them; the report counts such cases ("lost"), as
`window_coverage.py` does (0 on the test partition).

## Launches

- **10 December 2026, first launch** (both models). gemma finished: 1,076 answers of 1,080, 107 reports with all 10
  repetitions; 78456c4a has 6, because 4 repetitions failed 3 attempts each (answer not matching the schema, 19 failed
  attempts in all). Haiku stopped at 649 answers: the credit of Anthropic ran out, and the 1,293 failed attempts in
  `results/haiku-5.5-cloud/fails.csv` are all answers 400 with the message about the credit in `split.log` (refused
  requests, not billed). The script did not stop, because the message is only in the JSON lines of the log: corrected
  the same day (it now stops at the first such answer, or after 10 answers 400 in a row as `run.py`), and the report no
  longer fails when a model has no report with all the repetitions. The answers saved are unchanged. Haiku is resumed
  alone (`--model haiku-5.5-cloud`), so gemma gets no attempt beyond the 3 of the protocol.

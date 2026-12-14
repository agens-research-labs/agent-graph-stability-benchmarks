# From the paper to the folders

Every result of the paper, with its folder, its name in `bench.py` and its command. The rows are grouped by experiment and analysis type (checked against the draft of 10 December 2026); the simulations with a fake a-graph, which the
paper does not cite, the figures and the check of the published code, cited in the reproduction material, come last. The column
Review says when a row was added during a review of the work. The commands run from the folder named, in a copy (see
[reproduce.md](reproduce.md)).

## Runs with the models

| Paper | Review | What | `bench.py` test | Folder | Run | Report only | Saved run |
|---|---|---|---|---|---|---|---|
| §5.3, §6.4, §6.5, §6.7 | third | Single node against graph A of benchmark 4 on the validation partition, calls alternated | `benchmark-4-val` | `benchmark-4-val/` | `python3 run_val_rules.py` | `python3 run_val_rules.py --report-only` (folder names aside, the saved reports) | `results/<model>/` (10 December 2026, gemma 11:12–11:46, Haiku 11:48–12:31) |
| §5.4, §6.3 | first | The agent people of benchmark 3 on every input split gave it | `multi-input` | `multi-input-test/` | `python3 run_multi.py` | `python3 run_multi.py --report-only` | `results/haiku-5.5-cloud/` (5 December 2026, 13:36–14:20) |
| §5.4, §6.3 | second | The same, with the precision threshold (no new run) | `multi-input` (report) | `multi-input-test/` | | `python3 run_multi.py --report-only --report-name report-threshold.md` | `results/haiku-5.5-cloud/report-threshold.md` |
| §5.4, §6.3 | second | The same calls in random order | `multi-input-random` | `multi-input-test/` | `python3 run_multi.py --random-order --out haiku-5.5-cloud-random --compare haiku-5.5-cloud` | the same with `--report-only` | `results/haiku-5.5-cloud-random/` (7 December 2026, 13:15–14:07) |
| §5.4, §6.3 | second | People with gemma, random order | `multi-input-gemma` | `multi-input-test/` | `python3 run_multi.py --model gemma4-31b-cloud --random-order --out gemma4-31b-cloud-random` | the same with `--report-only` | `results/gemma4-31b-cloud-random/` (7 December 2026, 16:53–17:05) |
| §5.4, §6.3 | second | Finances with Haiku, random order | `multi-input-finances` | `multi-input-test/` | `python3 run_multi.py --agent finances --random-order --out haiku-5.5-cloud-finances-random` | the same with `--report-only` | `results/haiku-5.5-cloud-finances-random/` (7 December 2026, 19:10–20:14) |
| §6.1, §6.2, §6.7 | | Benchmarks 1 and 2 | `benchmark-1-2` | `benchmark-1-2/` | `python3 run.py` | `python3 run.py --resume-only` | `results/run_2026-11-25_13-50-47/` (13:50–23:01) |
| §6.2 | | Benchmark 3 window coverage on the validation partition (split only) | `val-windows` | `val-windows/` | `python3 run_val.py` | `python3 run_val.py --report-only` (rewrites `out.txt`, identical) | `results/<model>/` (10 December 2026, 08:45–09:26) |
| §6.2, §6.5–§6.7 | | Benchmark 3 | `benchmark-3` | `benchmark-3/` | `python3 run_v4.py` | `python3 run_v4.py --report-only` | `results/run_2026-12-01_12-17-56/` (12:17–14:59) |
| §6.4, §6.5, §6.7 | | Benchmark 4 | `benchmark-4` | `benchmark-4/` | `python3 run_rules.py` | `python3 run_rules.py --report-only` | `results/run_2026-12-04_14-18-03/` (14:18–16:38) |

## Analyses without models

The README of each folder says which outputs were checked to be identical when run again.

| Paper | Review | What | `bench.py verify` | Folder | Command |
|---|---|---|---|---|---|
| §5.3 | | Same input in the graph and with the fixed input | `fixed-input-tokens` | `fixed-input-tokens/` | `python3 fixed_input_tokens.py > out.txt` |
| §5.2 | | gpt-oss as split on line numbers (283 of 324 runs completed) | `split-line-test` | `split-line-test/` | `python3 test_split_line.py --report-only` (rewrites `report.md` from the saved answers, identical) |
| §5.2 | | gpt-oss as split on line numbers at reasoning `medium` (324 of 324 runs completed) | `split-line-test-medium` | `split-line-test/` | `python3 test_split_line.py --medium --report-only` (rewrites `report-medium.md` from the saved answers, identical) |
| §5.2 | | gpt-oss giving up on long reports | `debug-calls` | `split-prompt-test/` | `python3 debug_calls.py > debug_calls_out.txt` (reads the log at the level `debug` in `results/v4-debug/`) |
| §5.4 | first | The controls of the measure on every input (positive control, input that does not matter) | `multi-input-self-test` | `multi-input-test/` | `python3 run_multi.py --self-test` |
| §6.2 | | Why the context of the agents changes | `split-variation` | `split-variation/` | `python3 split_variation.py > out.txt` |
| §6.2 | | Benchmark 3 coverage with and without windows on the test partition | `window-coverage` | `split-variation/` | `python3 window_coverage.py > window_coverage_out.txt` |
| §6.3 | third | The text of reference of the current method, every repetition and a repetition at random (no new run) | `reference-text` | `multi-input-test/` | `python3 reference_text.py > reference_text_out.txt` |
| §6.4 | | Checks of the run of benchmark 4 | `check-run` | `benchmark-4/` | `python3 check_run.py > check_run_out.txt` |
| §6.4 | | Short fields with identical answers across repetitions in the benchmark 4 single-node baseline | `overlap-count` | `overlap-count/` | `python3 overlap_count.py > out.txt` |
| §6.4 | | Benchmark 4 rule coverage on the test, train and validation partitions | `rules-unseen` | `rules-unseen/` | `python3 rules_unseen.py > out.txt` |
| §6.5 | | Single node against split_fixed | `single-vs-fixed`, `empties-fixed` | `benchmark-3/` | `python3 single_vs_fixed.py`; `python3 empties_fixed.py > empties_fixed_out.txt` |
| §6.5 | | Empty answers in benchmark 4 | `empties` | `benchmark-4/` | `python3 empties.py > empties_out.txt` |
| §6.5 | | Year swaps in the finances of benchmark 4 (exploratory) | `year-swaps` | `benchmark-4/` | `python3 check_year_swaps.py > check_year_swaps_out.txt` |
| §6.6 | | Width of the answers | `range-measure` | `range-measure/` | `python3 range_measure.py` |
| §6.7 | | Empty answers in the long texts, benchmark 4 | `long-texts` | `benchmark-4/` | `python3 long_texts.py > long_texts_out.txt` |
| §6.7 | | Empty answers in the long texts, benchmark 1 | `long-texts-benchmark-1` | `long-texts-benchmark-1/` | `python3 long_texts_b1.py > long_texts_b1_out.txt` |
| | 14 December 2026 | Correspondence of the stored answers of benchmark 4 and of its validation replica with the annotations, kept apart from stability (exploratory; strict criterion main, lenient as sensitivity; list mentions joined by hand) | `list-candidates`, `annotation-agreement` | `annotation-agreement/` | `python3 list_candidates.py`; `python3 annotation_agreement.py` (unit tests: `python3 test_criterion.py`) |
| §3.5 | 14 December 2026 | Paired permutation test (sign flips) beside the sign test, on the same differences, with Holm in the same families (benchmarks 1 to 4 and the validation replica) | `permutation-test` | `permutation-test/` | `python3 permutation_test.py > out.txt` |
| | 14 December 2026 | Identical answers and disagreement probability between two repetitions (benchmarks 1 to 4 and the validation replica), and their association with the annotations in benchmark 4 (exploratory; protocol reviewed) | `response-disagreement` | `response-disagreement/` | `python3 response_disagreement.py` (unit tests: `python3 test_disagreement.py`) |
| | 14 December 2026 | How much of the dependence of the answer on the text the agent receives, I(Y;X) of `multi-input-test/`, is kept when the text is replaced by its coverage of the annotated value, I(Y;f(X)), with a shuffle reference (exploratory; protocol reviewed) | `context-features-count`, `context-features` | `context-features/` | `python3 context_features.py --count > out_count.txt`; `python3 context_features.py > out.txt` (unit tests: `python3 test_features.py`) |
| | first | The run of `run_multi.py` simulated with a fake a-graph (random answers: other numbers at every run) | (by hand) | `multi-input-test/simulation/` | `bash simulate.sh > simulate_out.txt` |
| | second | The same simulation, calls in random order; then for the agent finances | (by hand) | `multi-input-test/simulation/` | `bash simulate_random.sh > simulate_random_out.txt`; `bash simulate_finances.sh > simulate_finances_out.txt` |
| | 10 December 2026 | The run of `run_val.py` simulated with a fake a-graph (random line numbers: other numbers at every run) | (by hand) | `val-windows/simulation/` | `bash simulate.sh > simulate_out.txt` |
| | third | The run of `run_val_rules.py` simulated with a fake a-graph (random answers), both models | (by hand) | `benchmark-4-val/simulation/` | `bash simulate.sh > simulate_out.txt` |
| Figures 1–7 | | The configuration diagram in §5.3 and the plots of §6, §6.2, §6.3 and §6.5 (needs Matplotlib); Figure 7 (§6.5) reads `response-disagreement/report.md` and `annotation-agreement/report.md` | (by hand) | the top folder | `python3 figures/genera_grafici.py --benchmark paper_results` (writes `figures/output/`) |
| Reproduction material | | The published code is the code that ran ([provenance.md](provenance.md)) | `check-kept` | the top folder | `python3 check_kept.py > check_kept_out.txt` |

The simulations are not part of `verify`: their fake answers are random, so a rerun gives other numbers. `verify` also
rewrites the reports of the earlier tests below from their saved answers (`python3 bench.py list` names them).

## Folders read by the scripts

These folders hold earlier tests; they are in the package because the scripts above read files of theirs.

- `context-test/`: how many lines around a value an agent needs; `run_v4.py` takes the windows of benchmark 3 from its
  `report-2.md`.
- `split-line-test/`, `split-prompt-test/`: the prompts of split; benchmark 3 uses the prompt v4 and checks it against
  them; `split-prompt-test/results/v4-debug/` holds the log of gpt-oss cited in §5.2.
- `split-graph-test/`: the utility that numbers the lines, used by benchmark 3.
- `classifier-pilot/`: pilot of a line classifier, not used in the benchmarks; `range-measure/` reads its answers.

A few comments and protocols name other earlier tests (`keyword-rules/`, `keyword-analysis/`, `session-file-test/`),
which are not published: no script reads them. The comments are left as they were, so that the code stays the code
that ran.

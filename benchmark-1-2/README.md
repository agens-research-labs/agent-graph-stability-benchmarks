# Benchmarks 1 and 2

Benchmark 1 (every agent reads the whole report) and benchmark 2 (a model, split, copies the text of each agent), with
gpt-oss, gemma and Haiku, on the 108 reports of `data/test.csv`, 10 repetitions. The docstring of `run.py` describes
the configurations, the order of the runs and the results; models and settings are in `benchmark_config.yml`, the 28
fields and their groups in `fields.yml`. `benchmark-3/` and `benchmark-4/` import `run.py` and do not modify it.

## Configurations

| Benchmark | Configuration | What it runs |
|---|---|---|
| 1 | `single` | one node extracts the 28 fields |
| 1 | `graph` | five nodes, one per group of fields; people and finances also receive the answer of identity |
| 1 | `graph_fixed` | people and finances alone, on one answer of identity kept fixed |
| 2 | `split` | split copies the useful parts of the report for each group, five agents read them, a node validates the record |
| 2 | `split_fixed` | the five agents of split alone, on one answer of split kept fixed |

For every model, benchmark 1 runs first and benchmark 2 right after.

## Files

- `run.py`: runs the benchmarks (resumes after an interruption) and writes the metrics.
- `benchmark_config.yml`, `fields.yml`: configuration and fields.
- `graphs/<model>/`: the graphs, written by `run.py` from the configuration and checked with `a-graph --check`
  before every run.
- `utilities/clean.py`: removes from the report the characters some models do not write correctly in a JSON answer.
- `data/test.csv`: the test set of RealKIE, charities (in the archive of the package, see `docs/data.md`).
- `results/run_2026-11-25_13-50-47/`: the run of the paper (in the archive), 25 November 2026, 13:50–23:01:
  `benchmark_1/` and `benchmark_2/` (logs of a-graph, answers, metrics), `kept/` (the code and graphs that ran),
  `run.log`.
- `benchmark_progress.json`: the state of the run of the paper.

## Commands

    python3 run.py                  # runs the benchmarks, or resumes the run in benchmark_progress.json
    python3 run.py --model NAME     # one model of benchmark_config.yml only
    python3 run.py --resume-only    # only writes the metrics of the runs done so far

From the top folder: `python3 bench.py run benchmark-1-2` (a new run in a copy) and
`python3 bench.py report benchmark-1-2` (the metrics of the run of the paper rewritten in a copy and compared with
it; identical, checked on 10 December 2026).

# The split graph with the prompt of split chosen for each model

Test of the whole graph of benchmark 2 (split, the five agents, validate) where only the node split changes, with the
prompt of `split-prompt-test/` that worked best for each model: v4 (line numbers) for gpt-oss and Haiku, v1 (copied
text) for gemma. 5 reports, 3 repetitions. gpt-oss runs every node at reasoning `medium`, the single node too. The
docstring of `test_split_graph.py` describes the variants and the measures.

## What the paper uses

- **`number_lines.py`**: the input utility of split that numbers the lines of the report and saves them in a file of
  the run of a-graph. Benchmark 3 (`benchmark-3/run_v4.py`) uses it unchanged.
- **`graphs/haiku-5.5-cloud/split.yml`**: `split-line-test/test_split_line.py --check` checks that the prompt v4 is the
  system prompt of its node split.
- `rebuild_sections.py` (line numbers to the five sections of benchmark 2) is the utility from which
  `benchmark-3/utilities/rebuild_windows.py` was written; benchmark 3 does not run it.

## Files

- `test_split_graph.py`: runs the test (resumes after an interruption) and writes `report.md`.
- `graphs/<folder>/split.yml`, `results/<folder>/`: graphs, answers, logs and failures; `<folder>` is the model,
  followed by the prompt when it is not v4, or by `-medium`. `results/gemma4-31b-cloud/` and
  `results/gpt-oss-20b-cloud/` hold the first runs with v4, not used in the report; `results/gpt-oss-20b-cloud-v6/`
  a variant of v4 dropped (see the docstring).

## Commands

    python3 test_split_graph.py --report-only     # report.md

Checked on 10 December 2026 on a copy of the package: `report.md` comes out identical. Without `--report-only` the
script calls the models (see the top-level README for what they need).

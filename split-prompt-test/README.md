# Prompts of split

Tests of the node split alone, before benchmark 3: five prompts (v1 to v5) on 5 reports of RealKIE, 3 repetitions,
for each model of `benchmark-1-2/benchmark_config.yml`. Each prompt is compared with split of benchmark 2 on the same
reports (the saved run `benchmark-1-2/results/run_2026-11-25_13-50-47/`, only read). The docstring of `test_split.py`
describes the prompts.

## What the paper uses

- **The prompt v4** (one list of line numbers for each of the 28 fields) and the numbering of the lines of the report:
  `benchmark-3/run_v4.py` and `split-line-test/test_split_line.py` import them from `test_split.py`.
- **The diagnostic run of gpt-oss with the prompt v4 at log level `debug`** (§5.2): the log in
  `results/v4-debug/gpt-oss-20b-cloud/split.log` holds the prompt, the answer and the reasoning of each of the 21 calls;
  `debug_calls.py` lists them, model-free.

## Files

- `test_split.py`: runs the test of a prompt (resumes after an interruption) and writes its report.
- `report_v1.md` … `report_v5.md`, `report_v4-debug.md`: the reports; `graphs/<prompt>/<model>/`: the graphs;
  `results/<prompt>/<model>/`: answers, failures and logs.
- `debug_calls.py`, `debug_calls_out.txt`: the 21 calls of the diagnostic run.

## Commands

    python3 test_split.py --prompt v4 --report-only                               # report_v4.md (likewise v1 to v5)
    python3 test_split.py --prompt v4 --model gpt-oss-20b-cloud --debug --report-only   # report_v4-debug.md
    python3 debug_calls.py > debug_calls_out.txt

Checked on 10 December 2026 on a copy of the package: the six reports and `debug_calls_out.txt` come out identical.
Without `--report-only` the script calls the models (see the top-level README for what they need).

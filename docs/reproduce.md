# Reproducing the results

## Setup

    pip install -r requirements.txt
    python3 bench.py setup

`setup` prints the versions of Python, PyYAML and a-graph, checks that the archive `paper_results.tar.xz` holds
exactly the files listed in `paper_results.sha256`, copies the code of the folders into `paper_results/`, extracts the
archive there and checks the sha256 of its 343 files. Then it makes `paper_results/` read-only. If `paper_results/`
exists, `setup` only checks it again.

## The command line

`bench.py` never writes in `paper_results/`. Every other command copies `paper_results/` into a new folder of `runs/`
(`runs/<label>-<date>_<time>-<microseconds>/`, about 460 MB) and works there, so the results of the paper cannot be overwritten.
`python3 bench.py` with no arguments opens an interactive menu with the same commands.

| Command | What it does |
|---|---|
| `python3 bench.py` | an interactive menu with the commands below |
| `python3 bench.py setup` | builds `paper_results/` from the archive and checks its 343 files; if it exists, checks it again |
| `python3 bench.py list` | the tests, the analyses and the sections of the paper |
| `python3 bench.py run <test> [--model M]` | a new run of a test with the models, in a copy where the saved run of that test is moved aside (to `<name>.paper`) |
| `python3 bench.py run <test> [--model M] --prepare` | only makes that copy, without starting: change its files (for another model, see "Changing the model" in the README), then `resume` |
| `python3 bench.py resume runs/<folder>` | resumes a run that stopped, or starts a prepared one, in its copy |
| `python3 bench.py report <test>` | rewrites the report of the saved run in a copy and compares the files written with the paper |
| `python3 bench.py report <test> --in runs/<folder>` | the report of a new run, in its copy |
| `python3 bench.py check <test>` | writes the graphs of a test and checks them with `a-graph --check`, in a copy |
| `python3 bench.py verify [<analysis> ...]` | reruns the analyses without models in one copy, compares every file written with the paper, and writes `verify.txt` there |
| `python3 bench.py clean [runs/<folder> ...] [--yes]` | deletes copies, after a question: without names, those of report, check and verify; a copy made by `run`, which holds the answers of a new run with the models, only when named |
| `python3 bench.py pack` | for the maintainer: builds the archive and `paper_results.sha256` from a folder that holds the results in clear |

The names of the tests and of the analyses are in [paper-map.md](paper-map.md) and in `python3 bench.py list`.

## Runs with the models

A run with Haiku needs `ANTHROPIC_API_KEY` in the environment; a run with gpt-oss or gemma needs Ollama at
`http://localhost:11434` with access to its cloud models. The menu checks the key before it starts and asks for a
confirmation, since the runs cost money.

Ctrl+C during a run reaches the script of the test: once, no new run starts and the runs in progress end and are
recorded; twice, the runs in progress are stopped too. `bench.py resume runs/<folder>` then goes on from where it
stopped. Every script writes its graphs from its configuration and checks them with `a-graph --check` before running
anything.

## The analyses without models

`verify` reruns 47 analyses: those of [paper-map.md](paper-map.md), the reports of the saved runs and the reports of
the earlier tests read by the scripts. `permutation-test` was added on 14 December 2026 and run on its
own in the package, twice (about 12 minutes each, `out.txt` identical). Two more, `list-candidates` and
`annotation-agreement`, were added the same day and run on their own in the package, twice (about 4 minutes each,
files identical to those of the working project). `response-disagreement` was added the same day and run on its own in the package, twice (about 6 minutes each, files identical to those of the working project). Two more, `context-features-count` and `context-features`, were added the same day and run on their own in the package, twice (about 3 and 5 minutes; each output identical in the two runs, and identical to that of the working project except the lines that name the folders read, `context-features/PROTOCOL.md`). On 11 December 2026, on a copy of the package as published, the other 41 ended
without errors in about 31 minutes. Every file they wrote was identical to the paper except three differences that
the READMEs of the folders declare and `verify` names:

- `classifier-pilot/report.md` and `report-short.md`: input-token lines added to `pilot.py` after the
  reports were written;
- the two reports of `benchmark-4-val/`: the folder names;
- `multi-input-test/results/haiku-5.5-cloud/report.md`: kept as written on 5 December, before the lines of the
  precision threshold that the current script adds (they are in `report-threshold.md`).

The simulations with a fake a-graph are not part of `verify`: their fake answers are random, so a rerun gives other
numbers, not identical files. They run by hand, in a copy, and need no model.

### Interpreting verification results

The command fails on a nonzero analysis exit, a new or deleted output, or an unexpected change.
For the exceptions above it checks both the exact relative path and the regenerated bytes.
The classifier reports may add only the recorded token counts at their original positions.
The validation reports may replace only the original folder name. The multi-input report
must match the archived `report-threshold.md`. A changed number in any of these files fails verification.

For `bench.py check benchmark-3` and `bench.py check benchmark-4`, the progress file is
moved to `progress.json.paper` inside the working copy before the graphs are regenerated.
For an updated release, start in a fresh directory, since setup reuses an existing snapshot.

## Figures

The script `figures/genera_grafici.py` draws the benchmark configurations in Figure 1 and generates Figures 2–7
from the saved reports and CSV files. It uses Matplotlib (tested with 3.11.2). From the top folder, after
`bench.py setup`:

    pip install matplotlib
    python3 figures/genera_grafici.py --benchmark paper_results

The script reads `paper_results/` and writes seven PNG files and a vector PDF in `figures/output/`. Figure 3 uses the
`split` versus `split_fixed` rows in the benchmark 2 and 3 metrics CSVs. It plots the paired entropy difference for
the short fields of each extraction agent, with 95% bootstrap intervals and Holm-adjusted sign-test markers.
Figure 4 compares the context and precision estimates. In its panel B the shaded band is the precision margin of ±0.022 bits, and two short dashed markers on the Gemma row show Gemma's own margin of ±0.019 bits, half of its difference `split_fixed` against single node (0.038 bits, `benchmark-3/single_vs_fixed.txt`; `multi-input-test/README.md`). In Figure 5, the area of each marker is proportional to the document count at the reported pair of entropy estimates. Figure 6 contrasts empty answers and entropy contributions. The first two groups use the labels “Coverage criterion met” and “Incomplete coverage”. A list with only some of its annotated items in the passage belongs to the second group. Figure 7 (`06-stabilita-corrispondenza.png`) compares the single node with graph A of benchmark 4, Gemma and Haiku, test and validation. Panel A splits the 2,808 document–field pairs of the 26 short fields into always empty, identical non-empty and variable answers across the 10 repetitions; the counts are the pooled invariant pairs and the invariant empty pairs, “26 short fields”, “single vs A”, of `response-disagreement/report.md`. Panel B shows the strict recall difference, single node minus graph A, with its 95% paired bootstrap interval, for the covered and the missed pairs (labels “Coverage criterion met” and “Incomplete coverage”) of `annotation-agreement/report.md`; unlabelled pairs are not included. The script reads every number from the two reports.

## Commands by hand

The commands in the READMEs of the folders work too, run from the folder of a copy (`cd runs/<copy>/<folder>`): the
folders in clear hold no results and no data. Each run command resumes a run that was interrupted; a new run needs the
progress file of the folder moved away (`benchmark_progress.json` in `benchmark-1-2/`, `progress.json` in
`benchmark-3/` and `benchmark-4/`, `results/<model>/` in the others). `run_v4.py`, `run_rules.py`, `run_val.py` and
`run_val_rules.py` also take `--model <name>` (one model only) and `--check` (only write the graphs and check them).

## Disk

About 1 GB for `paper_results/` and the first copy in `runs/`; about 460 MB more for every other copy. `bench.py clean`
deletes the copies.

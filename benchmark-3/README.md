# Benchmark 3: split on line numbers, for gemma and Haiku

Question: is a graph where split gives line numbers (instead of copying text) more stable than the single node on the
108 reports of RealKIE charities, and in which node does the remaining instability arise? The measure is stability
(entropy of the answers over 10 repetitions), not accuracy; the share of empty values is the control measure.

Section 5.3 describes the windows. The scripts use [the context study](../context-test/PROTOCOL.md) and
[the split prompt tests](../split-prompt-test/README.md). Historical files call this benchmark v4.

## Configurations, per model (gemma4-31b-cloud, then haiku-5.5-cloud)

| Configuration | What runs | a-graph runs per repetition |
|---|---|---|
| `single` | the single node of benchmark 1, unchanged | 1 |
| `split` | the graph split of benchmark 2 with split on prompt v4 (line numbers) and the windows of the agents | 1 (7 model calls) |
| `split_fixed` | the five agents alone, on one answer of split | 5 |

108 reports, 10 repetitions, model settings of `benchmark-1-2/benchmark_config.yml`. The single node runs first
and the graph right after, so they see the model at the same time.

## What each agent receives

`utilities/rebuild_windows.py`, the output utility of split, gives each agent the lines split names for the fields of
its group, each with k lines above and below, k being the window of the field for the model in `windows/<model>.json`:
the minimal context of `context-test/report-2.md`; 10 where the table says none (gemma: postcode and firm of the
examiner); 0 for the two long texts. `run_v4.py` writes the windows from that table at every start.

## Files used, read-only

- `benchmark-1-2/run.py`: runs, attempts, errors of the service, resume, measures; the single node, the agents,
  `validate`, `section.py`, `aggregate.py`, `clean.py`. `run_v4.py` points it to this folder and to the three
  configurations.
- `split-prompt-test/test_split.py`: the prompt v4 and the numbering of the lines.
- `split-graph-test/number_lines.py`: the input utility that numbers the lines.
- `context-test/report-2.md`: the windows.

Before any run, `run_v4.py` checks that split has the prompt, schema and model of `split-line-test`, that the agents,
`validate`, the single node and the fixed agents are those of the benchmark, and checks every graph with
`a-graph --check`.

## Commands

    agraph_test /usr/bin/python3 run_v4.py           # the benchmark, or its resume
    python3 run_v4.py --model gemma4-31b-cloud       # gemma only, no key of Anthropic needed
    python3 run_v4.py --check                        # only the graphs and their checks
    python3 run_v4.py --report-only                  # only the report
    python3 single_vs_fixed.py                       # single against split_fixed (no model called)
    python3 empties_fixed.py > empties_fixed_out.txt # the same, split by whether the agent had the value (no model)

## Progress and resume

At the start the plan; every 10 seconds a line for the part in progress (runs done of the part, failed attempts,
elapsed, time left for the part); every minute a line `OVERALL` for the whole benchmark. To resume after any stop, run
the same command again: the finished runs are kept, a run that was interrupted is done again, and a last line left
incomplete in the files is taken away first. A resume with a changed file of the run (kept in `kept/`) is refused.

A run of split that fails after its lines were numbered (an answer not valid, a timeout) leaves its file in
`<tmp>/a-graph-doc/`. It is harmless: every run writes the file of its own session before reading it, and every line
given to the agents is checked to be a line of its own report (a mismatch stops everything).

## Checked before the first run (1 December 2026)

A simulation with a fake a-graph (real utilities, random answers in place of the models, 2% of the answers not valid,
0.5% errors of the service, one report whose split always fails), both models, all 6,480 repetitions: stopped with
Ctrl+C and with two lines then cut by hand, resumed to the end. The text of every agent (11,930 sections) equals the
one recomputed independently from the numbered lines, the answer of split and the windows; no repetition is missing or
counted twice; the report that always fails is left out of split and split_fixed; split_fixed uses the answer of split
of the lowest repetition; a resume with a changed file is refused. The single node, the agents, `validate` and the
fixed agents are equal to the graphs of the benchmark, and split to that of `split-line-test` (checked by `run_v4.py`
at every start).

## Results

`results/run_<date-time>/`: `benchmark_v4/output/<model>/` (answers, processed and failed runs),
`benchmark_v4/observability/<model>/` (logs of a-graph), `report/<model>.md` and `report/metrics.csv`, `kept/`,
`run.log`.

## Single node against split_fixed (decided after the run, 1 December 2026)

`single_vs_fixed.py` compares, on the saved answers of the run in `progress.json`, the single node with split_fixed,
where every agent receives the same text in all the repetitions: is a graph of specialized agents, each with a text
that does not change, more stable than one node that extracts all the fields? Same measures as the report (mean
entropy of the 26 short fields, bootstrap interval, exact sign test, empty values); one comparison per model, so the
p-value is not corrected. It writes `single_vs_fixed.txt` (identical at every run). Result of 1 December 2026:
split_fixed more stable than single with both models (gemma 0.052 against 0.090, p 0.040; Haiku 0.123 against 0.166,
p 0.003).

## Check on the empty values of split_fixed (4 December 2026)

split_fixed leaves more values empty than single (28.5% against 26.1% with gemma, 29.6% against 27.1% with Haiku).
`empties_fixed.py` (model-free, written after the graph of the rules, `benchmark-4/empties.py`, with the same classes and
matching) tells whether split_fixed is more stable only because of this. Every report × short field is covered (the
labelled value is in the text the agent reads, that is its section of the answer of split used by split_fixed, with the
section identity for people and finances), missed (labelled, not in that text) or unlabelled (no labelled value in the
report). For every class it gives the empty values and the mean entropy of single and split_fixed, then the comparison
per report on the covered pairs only, and the share of the difference of entropy, summed over all the pairs, that comes
from each class (line added on 4 December 2026, night). Output in `empties_fixed_out.txt` (two runs identical). Result: on the covered
pairs split_fixed and single are about as stable (gemma 0.050 against 0.060, p 0.64; Haiku 0.104 against 0.101,
p 0.67); the advantage of split_fixed comes from the unlabelled and missed pairs.

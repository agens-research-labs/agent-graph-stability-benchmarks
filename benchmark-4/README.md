# The graph of the keyword rules

Benchmark on the 108 annual reports of RealKIE charities (`benchmark-1-2/data/test.csv`), for gemma4-31b-cloud
and Haiku 5.5, written on 4 December 2026.

## Questions

1. When code selects the lines for each extraction agent, is the graph more stable than the single node?
2. Is the people group more stable when it is split into three agents, each with the lines of its own fields, than
   when one agent reads all of them? The hypothesis is that an agent whose text holds more varied topics gives more
   dispersed answers.

The measure is stability, not accuracy. The share of empty values is the control measure: an agent that always
answers empty is stable but does no work.

## Configurations

For every model, in this order, with 10 repetitions on each report:

| Configuration | Graph | What it is |
|---|---|---|
| `single` | `graphs/<model>/single.yml` | the single node of benchmark 1, unchanged |
| `rules` (A) | `sources/rules.yml` | identity, then addresses, people, finances and texts in parallel, then validate; one agent for people |
| `rules_people3` (B) | `sources/rules_people3.yml` | the same graph with people split into examiner, trustees and others |

- Every agent reads the lines of the report that its rule in `utilities/rules.py` selects, after `clean.py` of the
  benchmark. People (or its three agents) and finances also read the lines of the identity rule, as in benchmark 2
  they read the section identity.
- No agent reads the answer of another node. Identity runs first only because a parallel group of a-graph starts
  with one node. Its answer goes only to validate, through a blackboard, and validate is not measured.
- The rules give the same lines at every repetition, so no agent receives instability from another node. For this
  reason there is no configuration with a fixed input, unlike benchmarks 2 and v4.
- Prompts: those of the agents of benchmark 2 and v4 (`run.py`: `AGENT`, the list of fields, `AGENT_CONTEXT`), and
  the system prompt of validate of the same benchmarks. Model settings: those of `benchmark_config.yml`.
- The two sources are written for Haiku. `run_rules.py` writes the graphs of both models from them, with the
  settings of each model in `benchmark_config.yml`.

## The rules

`utilities/rules.py` implements the keyword rules described below. On
4 December 2026 the labelled values these rules missed in the 108 reports were read one by one, model-free, and the
rules were corrected as follows:

- addresses: a postcode is also found when OCR changed a digit into a letter (O, I, l, S) or broke its spaces, as
  long as it keeps at least one real digit; the address may start up to 6 lines above the postcode (it was 4);
- finances: more words for the totals, and the lines of numbers only up to 4 lines below a keyword line;
- identity: the first 10 lines (it was 5), more words, and the 2 lines below each keyword line;
- people: one rule per kind of field. The examiner rule takes the short lines after the end of the examiner's
  report. The trustees rule takes the list after a short heading. The others rule covers donors and employees.
  `people` is the union of the three, for graph A;
- texts: unchanged.

## Commands

```
cd benchmark-4
agraph_test /usr/bin/python3 run_rules.py                 # runs the benchmark (gemma, then Haiku), or resumes it
python3 run_rules.py --model gemma4-31b-cloud             # gemma only (no key of Anthropic needed)
python3 run_rules.py --check                              # only writes the graphs and checks them
python3 run_rules.py --report-only                        # only writes the report of the runs done so far
```

Before anything runs, `run_rules.py` checks that the graphs are what was decided, and stops otherwise:

- the single node is that of the benchmark;
- A and B are the same except for the people part;
- every agent answers its fields with the schema of `run.py`;
- the prompts are those of benchmark 2 and v4;
- no agent takes the answer of another node;
- `a-graph --check` passes on every graph.

Progress, resume after any interruption, Ctrl+C and the kept files work as in benchmark v4: see the docstring of
`run_rules.py`.

## Report

`results/run_<date-time>/report/<model>.md` and `metrics.csv`:

- single against A and against B: mean entropy of the 26 short fields, of the short fields of each group, and the
  text dispersion of the two long texts;
- A against B: mean entropy of the 7 fields of people, of the fields of each of the three agents of B, and, as a
  control, of the 19 short fields of the other groups, whose agents are the same in A and B;
- Holm correction over the 21 comparisons of each model; empty values (all short fields, and the fields of people);
  failures.

## Check on the empty values

The graphs leave more values empty than the single node (report, "Empty values"). `empties.py` (model-free, written
after the run of 4 December 2026, so not planned before it) tells whether the graphs are more stable only because of
this. It reads the saved answers of the run in `progress.json` and puts every report × short field in one class, for
each graph:

- covered: the labelled value is in the lines the agent receives (single-value fields: any labelled value; list
  fields: all of them);
- missed: the report has a labelled value, but not in the agent's lines;
- unlabelled: the report has no labelled value for the field.

For every class it gives the share of empty values and the mean entropy of the single node and of the graph; then, on
the covered pairs only, the comparison per sample with the same interval and sign test as the report (not corrected).

```
python3 empties.py > empties_out.txt
```

Output of the run of 4 December 2026 in `empties_out.txt` (two runs identical, about one minute).
Added on 4 December 2026 (night), for the paper: one line per comparison with the share of the difference of
entropy, single minus graph, summed over all the pairs, that comes from each class (the other lines unchanged).

## Check on the long texts

The report shows that with gemma both graphs are more stable than the single node on `accounting_basis` (text
dispersion). `long_texts.py` (model-free, written on 5 December 2026, after the run, so not planned before it) tells
whether this too comes from empty answers. For every model, graph and long text it gives the share of empty answers
(no word) in the single node and in the graph, and puts every report in one of two classes:

- never empty: all the repetitions of both configurations have some text;
- some empty: at least one empty answer in one of the two configurations.

For each class it gives the mean dispersion (1 - ROUGE-L, as in the report) of the single node and of the graph, and
the share of the difference, single minus graph, summed over the reports, that comes from it. On the never empty
reports only it gives the same bootstrap interval and sign test as the report (not corrected). An empty answer
against a non-empty one has dispersion 1, two empty answers have dispersion 0.

```
python3 long_texts.py > long_texts_out.txt
```

Output in `long_texts_out.txt` (two runs identical). With gemma, `accounting_basis` is empty in 23.9% of the answers
of the single node and in 36.1% of those of graph A; 97% of the advantage of graph A (99% of B) comes from the reports
with some empty answer, and on the 69 never empty reports the two are equally stable (0.016 and 0.014, p = 0.23).

## Checks of the run

`check_run.py` (model-free, written after the run of 4 December 2026 for the reviewers) checks the run in
`results/run_2026-12-04_14-18-03/` and changes no file of the project:

1. every model and configuration has 108 reports × 10 repetitions, with no duplicate and no failure;
2. the kept files match after [documented path and description edits](../docs/provenance.md);
3. with Haiku, the input tokens of every agent are the same in the 10 repetitions of each report, so every agent read
   the same text; only validate varies, since it reads the answers of the agents. With gemma the count is not usable,
   because Ollama counts only the tokens not already in its cache (for example 6,052 at the first repetition, then 4);
4. the utility chain of every agent (`clean.py`, then `rules.py`), run twice on every report as separate processes, as
   a-graph runs it, gives the same text in all 864 cases;
5. the report written again from a copy of the answers is identical to that of the run;
6. the single node gives about the same entropy and empty values on 1 December (benchmark v4) and 4 December.

```
python3 check_run.py > check_run_out.txt     # about two minutes
```

The saved output in `check_run_out.txt` includes the updated label for the metadata comparison.

## Check on year swaps

`check_year_swaps.py` (model-free, written on 10 December 2026, after the run, so exploratory and not planned before
it) looks for one observed case of an answer that is stable, has both values in the agent's text, and is still wrong:
the amounts of the two years put in each other's fields. It reads the saved answers of gemma4-31b-cloud, single node
and graph A.

- Pairs: report × item (cash in hand, net assets, net income) where the current and the previous year each have one
  labelled amount, the two differ, and both are in the text that the agent finances of graph A receives (rules
  finances and identity), with the comparison of `empties.py`. There are 158 (cash 65, net assets 59, net income 34).
- Flag: in all 10 answers of a configuration, the current-year field holds the amount labelled for the previous year,
  and the other way round. There are 2 flags, one per configuration.

A flag is a case to read, not a confirmed swap, because the labels can be wrong too. The script prints, for every
flag, the lines of the report with the amounts and the nearest lines with words and with a year above them. The two
flags were read in the report on 10 December 2026:

| Configuration | Report | Item | Labelled (current / previous) | Answered 10 times | Reading of the report |
|---|---|---|---|---|---|
| graph A | `76ea6269` | net assets | 551,402 / 555,108 | 555,108 / 551,402 | **real swap**: 555,108 is "Total funds brought forward" and 551,402 "carried forward" (555,108 − 6,133 + 1,716 + 159 + 552 = 551,402); in the form, 551,402 is under "Total funds" and 555,108 under "Last year 2015" |
| single | `07e16183` | net income | 7,762 / 9,793.42 | 9,793.42 / 7,762 | **labels swapped**: the columns are headed "Lat t Year  Th..year" (OCR of "Last Year  This Year"), so 7,762 is last year; the answer follows the columns |

So there is one confirmed swap, in graph A. Limits: only gemma, only the single node and graph A, only the three
items with two years; the check documents one case and measures no rate.

```
python3 check_year_swaps.py > check_year_swaps_out.txt     # a few seconds
```

Output of 10 December 2026 in `check_year_swaps_out.txt` (two runs identical).

## Checked before the first run

- `--check` passes. Each of six deliberate errors in copies of the sources stops it: a prompt, the description of a
  field, the model of an agent, the edges, a utility, a schema. So does an agent that takes the answer of another
  node.
- Simulation with a fake a-graph, which calls no model, runs the real utilities and fails on purpose. All 6,480 runs
  went through. Also checked: a stop with `kill -9` and a last line left half written (taken away and the run done
  again); errors of the service (retried); a report that always fails (left out); Ctrl+C (no new run starts);
  a resume with a changed file (refused); the report written twice (identical).

## Limits

- The rules were corrected by reading the values they missed in these same 108 reports, so they are fitted to the
  test data. The measure is stability, not accuracy, but this must be declared.
- Graph A sees a few more values of people than B, because the union of the three rules reaches lines that the rule
  of a single field does not.
- The prompts are those of the earlier benchmarks, kept for comparability. Compared with Anthropic's prompting
  guide ("Prompting best practices", read 4 December 2026), they use no XML tags, put the report after the
  instructions, have no examples, give some instructions without their reason, and validate is phrased as what not
  to do. These apply equally to the single node and to the graphs. The guide is for Claude models; it says nothing
  about gemma.

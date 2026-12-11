# Split line test: protocol

This protocol was fixed before any run. Its choices must not change once results have been seen; any later change is
recorded at the end of this file, with its date and reason.

## Question

When the node split answers line numbers (prompt v4), how often does it point to the lines of the values of each
field, for each model? So far this was measured only on 5 reports (`split-graph-test/`, notes §13), where gpt-oss often
gave the line next to the value in finances. The answer tells benchmark v4 how far from the line given by split the
window passed to an agent must reach.

## Instrument

The node split alone, run by a-graph, as in `split-prompt-test` with the prompt v4:
- the report is read from `benchmark-1-2/data/test.csv` (the original CSV) and cleaned by
  `benchmark-1-2/utilities/clean.py`, as in the benchmark;
- its non-empty lines are numbered as in `split-graph-test/number_lines.py`: each begins with its number in square
  brackets, counted from 1;
- the prompt is v4 (the prompt of split in `split-graph-test/graphs/haiku-5.5-cloud/split.yml`), word for word, and the
  same for the three models;
- the answer is the list of line numbers for each of the 28 fields; it is saved whole.

The benchmark folder is only read.

## Lines of the values

The labels of `test.csv` give the start and end of each labelled value in the text of the report. A labelled line of a
field is a non-empty line that holds at least one character of a labelled value of that field, with the method of
`context-test/test_context.py` (functions `nonempty` and `line_of`), plus 1 for the numbering from 1.

The labels refer to the text before cleaning, the numbers to the text after it. `clean.py` removes some characters
and changes quotes, but should not add or remove lines. Before any run the script checks, for every report, that the
non-empty lines before and after cleaning correspond one to one. A report where they do not is left out, and the fact
is written in the report.

## Sample

- All 108 reports of `test.csv`.
- All 28 fields. The two long texts are reported apart, since their value covers many lines.
- Three repetitions of each report.
- The order of the runs is shuffled with the seed 20261130.

## Models

The three models with the settings of `benchmark_config.yml` (gpt-oss with reasoning `low`, the level of the
benchmark), `max_tokens` of split as in `run.py` (`SPLIT_MAX_TOKENS`), and the retries of the benchmark for answers that
do not respect the schema and for service errors.

## Measures

For each field, report and repetition where the field is labelled:
- **Found**: at least one labelled line of the field is among the lines given.
- **Coverage**: the share of the labelled lines of the field that are given.
- **Empty**: no line given.

Each line given for a field falls in the first class it fits, in this order:
1. **labelled**: a labelled line of the field;
2. **same value**: a line not labelled for the field that contains a labelled value of the field of the same report
   (for amounts the same digits, for other values the same normalized text, `run.norm_text`); only values on one line
   are used;
3. **years**: for the six fields of cash, net assets and net income, a line with at least two different years between
   1990 and 2030 and no other number of three or more digits (the prompt asks for the line with the years at the head
   of the columns);
4. **other field**: a labelled line of another field;
5. **near**: within 2 lines of a labelled line of the field;
6. **other**.

For the classes 2 to 6 the distance from the nearest labelled line of the field is also reported (1, 2, 3 to 5, more
than 5). Lines given for a field that is not labelled in the report are counted apart, with the same classes 2 to 6
where they apply.

Further measures:
- **Overlap**: lines given in both / lines given in either, for each pair of repetitions, as in `split-graph-test`.
- **Failures**: failed attempts, and reports never completed after the retries. A report not completed counts as a
  failure of the model, not as a missing value.

Shares are given with 95% confidence intervals by bootstrap over the reports (2,000 draws, seed 20261130).

## Reading by hand

Before reading the results, up to 60 lines of the class "other" per model are drawn with the seed 20261130 and read by
hand into `other_classes.csv`, with these classes: the value in another form (the label missed it, or OCR changed
it); a related value (the previous year, another fund, another person of the same role); unrelated. The lines of the
class "years" are also read by hand, all of them if they are at most 60 per model, otherwise 60 drawn with the same
seed, to check the rule of class 3.

## Threats to validity

- The labels are not complete: a value can appear on lines that are not labelled (notes §8). Class 2 and the reading
  by hand separate these lines from real errors.
- Classes 2 and 3 are automatic rules; the reading by hand measures how often they are wrong.
- The prompt v4 was chosen on 5 of the 108 reports (notes §9).
- For gemma the prompt chosen so far was v1, which copies the lines. Here gemma uses v4, because benchmark v4 will use
  line numbers for all models.
- The test measures split alone: it does not say whether the agent then recognizes the value. That is the context
  test (notes §11 and §12).

## Size and estimated cost

108 reports × 3 repetitions = 324 runs per model, 972 in all. The reports hold about 3.1 million characters and 55,000
non-empty lines: with the numbers about 1 million tokens of input per pass, so about 3 million per model. Input: about
0.3 $ for Haiku, 0.4 $ for gemma and 0.2 $ for gpt-oss. Output (lists of numbers, plus the reasoning of gpt-oss) should
add less than 1 $. Estimated total: 1 to 2 $.

## Procedure

1. The script `test_split_line.py`, with a check of the lines before and after cleaning that calls no model.
2. A simulation with a fake a-graph in the scratchpad of the session: texts, numbering, classes and resume checked.
3. A pilot started by the user: gemma, 5 reports, 1 repetition, to measure cost and time.
4. The three models, started by the user (`agraph_test /usr/bin/python3 test_split_line.py`).
5. `report.md`, then the reading by hand.

## Changes

- 30 November 2026, before any run, while writing `test_split_line.py`:
  - the check of the lines found all 108 reports one to one after cleaning: none is left out;
  - the spaces and line breaks at the edges of a label are not part of the value, so a label that begins with the
    line break of the line above does not make that line a labelled line (found by checking the labelled lines with a
    separate method on 1,680 pairs of report and field: one differed, none after the change);
  - numbers that are not lines of the report are counted apart, outside the classes;
  - the lines read by hand, of both rules ("other" and "years"), are in the one file `other_classes.csv`, with a
    column `rule`; it is drawn by `test_split_line.py --hand` and never overwritten;
  - the pilot runs the first 5 reports of the shuffled order.
- 30 November 2026, after the runs, before reading the results:
  - `report.md` also gives the answers with no line for any of the 28 fields (64 of 283 for gpt-oss);
  - reading by hand: for the two long texts, "related" is a line of text on the subject of the statement (objectives
    and activities, or the policies of the accounts) and "unrelated" any other line (governance, reserves, the report
    of the examiner, page numbers); a line of the class "other" that is part of the heading of the columns with a year
    (one year, a split heading, or dates in another form, which the rule of class 3 misses) is written "years header";
    the lines of the class "years" are written "years header" or "not a years header".
- 30 November 2026, after the results (notes §18): a variant, gpt-oss with reasoning `medium` instead of `low`,
  everything else as in the main test (same 108 reports, 3 repetitions, prompt v4, `max_tokens`, measures). Reason:
  at `low` gpt-oss gave empty answers, and in the earlier test with the debug log its reasoning said it gave up for
  lack of time. Run with `python3 test_split_line.py --medium`; results in `results/medium/`, report
  `report-medium.md`. No reading by hand is planned for the variant.

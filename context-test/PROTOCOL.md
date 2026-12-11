# Context test: protocol

This protocol was fixed before any run. Its choices must not change once results have been seen; any later change is
recorded at the end of this file, with its date and reason.

## Question

For each field and each model, how many lines around a value must an agent receive to recognize that value correctly
and stably? The answer tells what the node split has to pass on to the agents. It addresses a defect seen in the graph
with the prompt v4 of split, where split pointed to the line of a value but not to the line that says what the value
is, and the agent left the field empty.

## Instrument

a-graph is the measuring instrument. The node under measurement is exactly the node of the graph; only the text it
receives changes, along a controlled factor. The principle is the same as in the fixed-input configurations of the
benchmark (graph_fixed and split_fixed), except that the input here varies by design instead of being held constant.

Each run of a-graph has these parts:
- the message given to a-graph states only the condition: report, field, occurrence and width of the window;
- the input utility `window.py` reads the report from `data/test.csv`, cuts out the window and gives it the form that
  `section.py` gives to the sections of split; it also saves the labelled values to a file of the run, with the method
  verified in `session-file-test`; the text then goes through `clean.py`, as in the benchmark;
- the node is the agent of the field's group, built by `run.graph_split_fixed`: the same prompt and model settings as
  the agents of split_fixed in benchmark 2;
- the output utility `score.py` compares the answer with the labelled values and returns the answer together with its
  scores.

`test_context.py` draws the conditions, launches the runs and computes the measures. Stability across repetitions is
computed in the script, since a single run of a-graph cannot see the others.

## Conditions

- **Window.** The lines of the value plus k lines above and k lines below, with k equal to 0, 1, 2, 5 or 10. Empty
  lines are not counted, as in the numbered report of split. These widths cover the distances of the keywords
  measured by `keyword-analysis/field_profile.py`.
- **Negative control.** The window of 5 lines without the lines of the value. There the value should not be
  recognized; a recognition there would come from the criterion or from the model, not from the text. Pairs whose
  value is also on another line of that window are left out of the control, since there it can be recognized
  legitimately.
- **Reference.** The whole report, run in the same test with the same agent, so that the comparison is made on the
  same day and with the model in the same state. The reference cannot be taken from benchmark 1, whose agents have a
  different prompt. With the whole report the input of an agent is the same for every field of its group, so it is
  run once for each pair of report and group, and its answer is scored for every field of the group drawn in that
  report.
- **Form of the input.** The agent receives the window as it receives its section in the graph with split. For people
  and finances, which in that graph also receive the section identity, the section identity is written `(nothing)`,
  the form `section.py` uses for an empty section. The prompt is therefore exactly the prompt of the graph. For these
  two groups the measure is a lower bound, because in the graph the agent also receives the identity of the charity,
  which its prompt names as a help to tell the current financial year from the previous one.

## Sample

- The 26 short fields. The two long texts are excluded: their value is a whole paragraph, so a window around it is
  meaningless.
- For each field, up to 30 reports among those where the field is labelled, drawn at random with the seed 20261128.
  Fields labelled in fewer than 30 reports use all of them.
- One labelled occurrence per report, drawn at random with the same seed. The first occurrence was ruled out because
  for the identity fields it lies on the cover page in most reports.
- Three repetitions of each condition.
- The order of the runs is shuffled with the same seed, so that a change of the service during the test is not
  concentrated on one width of the window.

## Models

The three models with the settings of `benchmark_config.yml`.

## Measures

- **Recognized.** For an amount, the answer has the same digits as the labelled value; the sign is not compared, and
  answers with a different sign are counted apart. For the other fields, answer and value are normalized as in the
  benchmark and must have the same digits, since a different number is never the same value. In addition, one of
  these must hold:
  - the two texts are at least 85% similar (`difflib` ratio), also once their spaces are removed, to tolerate OCR
    errors;
  - one text is contained in the other as a sequence of whole words, and the shorter has at least half the words of
    the longer, to tolerate a label that also includes the county or a qualification ("Tetbury GLOS" and "Tetbury",
    "R. J. Smith, F.C.A." and "R. J. Smith").

  For a list field, one element meeting the criterion is enough. Version 2 of the criterion (see Changes) adds three
  rules: postal codes must be equal character by character, apart from spaces and the characters OCR confuses
  (O and 0, I and L and 1, S and 5, B and 8, Z and 2); people must have the same surname (with OCR errors) and the
  same first given name or initial; a role is not the same as a wider one (a word such as vice or deputy in one value
  and not in the other). The criterion is implemented in `recognition.py`; the report scores every saved answer with
  its current version.
- **Empty.** The answer is empty.
- **Wrong.** The answer is not empty and is not recognized.
- **Stability.** The entropy of the three normalized answers (bits, Miller-Madow correction), as in the benchmark.
- **Minimal context.** The smallest window whose recognition rate reaches at least 95% of the rate obtained with the
  whole report. The threshold is relative because some fields are not recognized even with the whole report. When the
  rate with the whole report is zero, the minimal context is undefined and the field is reported as not recognized.
- **Control of the criterion.** Without models, on every pair: three valid variants of the labelled value (upper
  case; punctuation taken away; spaces and new lines collapsed) must be recognized, and one wrong value must be
  rejected (one digit changed, for a value with digits; the value of the same field in another report of the sample,
  for a value without digits). `python3 test_context.py --check-criterion` writes `criterion_check.md`.
- **Uncertainty.** A 95% interval for each rate, by bootstrap over the reports (4,000 resamples, as in the benchmark).

## Threats to validity

- **Wrong labels.** Some amount labels sit on rows other than the expected ones (for example "Total current assets"
  labelled as cash). They are all kept, since excluding them would require a judgement, and their number is reported
  as a limit.
- **Criterion of recognition.** The criterion was tried before the test on the answers of the single node of
  benchmark 1 (first three repetitions, whole report), which are not part of this test. The first criterion
  considered, that the answer contains the labelled value, recognized only 40–56% of the towns, because labels often
  include the county, and it counted as wrong the answers in which the agent had corrected an OCR error of the label
  ("61;885" and "61,885"). With the criterion adopted, recognition with the whole report ranges from 62% to 87% for
  donors, date of the report, town and net income, and from 87% to 100% for the other fields. Identical digits rule
  out false matches between close dates and amounts ("30 June 2019" and "30 June 2018"). Some correct answers remain
  unrecognized against a label badly damaged by OCR ("HDI IPA" and "HD1 1PA").
- **List fields.** For the roles of the trustees, a generic role such as "Trustee" can be recognized even when it
  belongs to another person in the window. The limit is smaller in small windows, which hold few names.
- **gpt-oss at `low`.** With the whole report, gpt-oss at `low` often abandons the task, so its reference is low and
  the relative threshold of the minimal context becomes easy to reach. For gpt-oss at `low` the minimal context must be
  read together with the absolute recognition rates.
- **Other values in the window.** The window of a field can hold values of other fields of its group. The agent
  extracts them, but only the field under measurement is scored.
- **Pilot.** A pilot with gemma, two reports per field and one repetition (309 runs, in `results/pilot`), checks
  that the instrument works. Its results are not analysed.

## Size and estimated cost

678 pairs of field and report: 30 reports for 21 fields, and all the reports for company number, donors, employees,
events and projects. With five windows and three repetitions these are 10,170 short runs per model, plus 1,002 runs
with the whole report (334 pairs of report and group, three repetitions each): 11,172 runs per model.

With the prices published by Ollama and Anthropic and an estimated number of tokens per run, the cost is about 3.7
dollars for gemma, 2.5 for gpt-oss and 3.9 for Haiku. The real cost per run is measured on the pilot.

## Procedure

1. Prepare the graphs, utilities and script, and simulate them with a fake a-graph.
2. Run the pilot with gemma (`python3 test_context.py --pilot`) and measure its cost per run.
3. Run the three models (`agraph_test /usr/bin/python3 test_context.py`), and the control of the criterion
   (`python3 test_context.py --check-criterion`).
4. Analyse the results according to this protocol (`report.md`).

## Changes

- 28 November 2026, before any run. While the script was written, the number of pairs of report and group
  turned out to be 334 rather than the 333 first estimated with a different random draw, and the size of the pilot
  was specified. No choice of the protocol changed.
- 28 November 2026, after the pilot and before any run of the test. The separate measure of gpt-oss with reasoning at
  `medium` was removed. The test measures the nodes with the settings of the benchmark; a measure at another
  setting answers a different question. No result of gpt-oss had been seen.
- 29 November 2026. Two controls were added: the negative control (the window without the value) and the control of
  the criterion, following the checks a verifier must pass in the harness adapters work of Hugging Face (20 November
  2026): a known-wrong answer must fail. They were decided at 12:03, while the main runs were in progress and before
  any of their results had been read; they were implemented at 12:30, after the main runs had ended and their report
  had been read. Neither control changes the conditions of the main runs, whose results are kept as they are. The
  negative control adds 1,743 runs per model (581 of the 678 pairs; the other 97 have the value on another line of
  the window).
- 29 November 2026, after the negative control. The negative control showed three kinds of different values that the
  criterion judged the same: postal codes differing in one character ("SL4 6DW" and "SL4 6DJ"), people with the same
  surname and different initials ("Mrs G. Henderson" and "Mr M. Henderson"), and a role inside a wider one
  ("Chairman" and "Deputy Chairman"). Version 2 of the criterion adds a rule for each. It was checked before being
  applied: on 29 hand-made difficult cases, all judged correctly; on the answers of the negative control, where no
  answer is any longer accepted by an error of the criterion (those still recognized have the right value, computed,
  inferred or written on another line of the window); on the value of the same field in another report, rejected in
  497 cases out of 498 (the one accepted is the same bank written differently); on the valid variants, all
  recognized. The criterion still accepts a text that differs from the label by one letter, to tolerate OCR errors
  the agent corrects ("Ladles" and "Ladies"); on the real answers this produces no false recognition. The analysis
  uses version 2, because version 1 has known defects; the report written with version 1 is kept as
  `report_criterion_v1.md`. The runs were not repeated: the report scores the saved answers again. With version 2 the
  minimal context changes for three fields only: the postal code of the examiner (Haiku 10 lines instead of 5; gemma
  none instead of 5), the name of the examiner (gemma 2 instead of 1, Haiku 5 instead of 2) and the names of the
  trustees (gemma 2 instead of 1).
- 29 November 2026, after the report of the first run and before any run of the second. The first run saved, for
  each run, only the answer for the field measured: `score.py` returned the whole answer of the agent, but
  `test_context.py` did not save it, and a-graph keeps no copy. The causes of its results therefore cannot be checked
  on the answers; for example, why with Haiku the city of the principal office is recognized in 80% of the reports
  with 0 lines and in 42% with 1. A second run (`--second`) repeats the same conditions, sample and order, and saves
  the whole answer; its results are in `results-2/` and `report-2.md`. The analysis uses the second run. The first
  run is kept as it is and is compared with the second as a replication. Before the second run, the script was
  simulated with a fake a-graph on gemma: all 12,915 runs saved the whole answer, the conditions and their order
  were those of the first run, the graphs were identical, and no file of the first run changed.
- 29 November 2026, after the second run. Some labels of addresses and banks span more than one line of the report
  ("Horsham\nWest Sussex"), and agents often answer with one of those lines. Version 2 judged such an answer by the
  share of the words of the label it contains, so the same kind of answer was recognized or wrong by the number of
  words ("Buckfastleigh" for "Buckfastleigh\nDevon" recognized, "Horsham" for "Horsham\nWest Sussex" wrong). Version 3
  of the criterion recognizes, for the street, the city and the bank, an answer equal to one whole line, or to
  consecutive lines, of the label, with no letter of difference: a trial with a tolerance of one letter accepted
  "East Sussex" for "Horsham\nWest Sussex" and "94B" for "94A". It was checked before being applied. On the answers
  of the second run, 444 change from wrong to recognized and none the other way; all were read, and each is one line
  of the label. In the negative control, 4 more answers are recognized; all are "Cardiff", written in the window as
  "Cardiff Gate Business Park". The lines of the labels of the same field in other reports are rejected in 6,435
  cases out of 6,464; the 29 accepted are the same bank written differently, accepted by version 2 too. The control
  of the criterion gives the same results as with version 2. Of 14 hand-made cases with a known answer, 13 are judged
  correctly; "Fulbourn" for the OCR error "Fulboum\nCambridge" is still judged wrong, as by version 2. A county alone
  is accepted as a city ("West Sussex"), as by version 2 for that label. The analysis uses version 3; the reports
  written with version 2 are kept as `report-2_criterion_v2.md`, `report_criterion_v2.md` and
  `criterion_check_v2.md`. With version 3 the minimal context of the second run changes for one field only: the city
  of the principal office with Haiku (0 lines instead of 5).
- 30 November 2026, while the answers of gpt-oss were read one by one. A person is compared by surname, taken as the
  last word once honorifics and letters after the name are removed; a word missing from those lists became the
  surname. Of the 63 labels of people in the sample, three end with such a word ("A.E.G. de Capell Brooke Esq.", "P A
  Nicholls MBE MAAT", "Charlotte Cross FCCA BSc IMA"): "P A Nicholls" was judged wrong and "MAAT" recognized. Version
  4 of the criterion adds esq, maat and ima to the letters after the name, and brig to the honorifics ("Brig. A
  Berry"). It was checked before being applied: of the 83,682 scored answers of both runs, 114 change, all from wrong
  to recognized and all in the names of the examiner and of the trustees (first run 56, second run 58); all were read,
  and each is the labelled person ("Charlotte Cross", "P A Nicholls", "A.E.G. de Capell Brooke"). The negative control
  does not change. In the control of the criterion the valid variants are still all recognized, and 4 more wrong
  values are rejected (1,073 of 1,422 instead of 1,069). The minimal context does not change in either run. Two kinds
  of answer are still judged wrong: a name followed by other text ("Trevor T Dimmock FCA Ivy House"), and "Haysmacintyre
  LLP" for the label "haysmacintyre", which is the name of a firm. Some labels of the name of the examiner are names of
  firms ("Spurling Cannon", "Plummer Parsons", "Saffery Charnpness", "haysmacintyre", "David Owen & Co") and one label
  of an employee is a role ("Pastoral Director"); they are kept, as the other wrong labels. The analysis uses version
  4; the reports written with version 3 are kept as `report-2_criterion_v3.md`, `report_criterion_v3.md` and
  `criterion_check_v3.md`.
- 1 December 2026, before any run at `medium`. Benchmark v4 runs the graph of gpt-oss with every node at reasoning
  `medium` (notes, section 18: split at `low` gives up on the task). The minimal context of gpt-oss measured by this
  test is at `low`, the setting of benchmarks 1 and 2, so it does not apply to that graph. The measure at `medium`,
  removed on 28 November because it answered a question other than the benchmark's, now answers the question of the
  benchmark it serves, and is added as a separate run (`--medium`, model `gpt-oss-20b-cloud-medium`): the same sample,
  conditions, order, negative control, three repetitions and criterion; only the reasoning of the node changes (the
  graphs are identical to those of gpt-oss in `graphs-2/` except the line `reasoning`). Results in `results-medium/`,
  graphs in `graphs-medium/`, report `report-medium.md`; the pilot (`--medium --pilot`, 356 runs, the negative
  control included) is in `results-medium/pilot/` and is not analysed. The files of the first and second runs are
  not changed. Before any run the script was simulated with a fake a-graph: all 12,915 runs saved the whole answer,
  with the same keys as the second run of gpt-oss; every graph had reasoning `medium`; a second call resumed with no
  run to do; no file of `context-test/` other than `test_context.py` and this file changed. No result at `medium` had
  been seen.
- 1 December 2026, after the pilot at `medium` and before the full run. Two changes to `test_context.py`, which touch
  no condition and no measure. A progress line every 100 runs gives the runs left, an estimate of the minutes to go
  and the failed attempts so far. When the script resumes, a last line of `runs.jsonl` left incomplete by a sudden
  stop (power cut, killed process) is taken away, so that the file can be read and that run is done again; before,
  the script would have stopped with an error. Both were simulated with a fake a-graph that fails 2% of the attempts:
  a run killed after 90 seconds, with its last line then cut in half, resumed from 1,751 runs, took the incomplete
  line away and ended with 12,915 runs, each key once, the cut one included.

# Annotation agreement: protocol

Written on 14 December 2026, before any script and before any count on the answers. Reviewed once (same day); the
changes asked by the review are part of this text. No model is called and no benchmark is run again.

## Question

How often do the stored answers of benchmark 4 (`benchmark-4/`, test partition) and of its validation replica
(`benchmark-4-val/`) correspond to the RealKIE annotations, for gemma and Haiku, in every configuration?

The measure is kept apart from stability and containment. It is exploratory: no hypothesis is fixed in advance, no
p-value is computed, and no figure is a measure of accuracy, because the annotations do not mark every value.

## Data

- Test: `benchmark-4/results/run_2026-12-04_14-18-03/`, models `gemma4-31b-cloud` and `haiku-5.5-cloud`,
  configurations `single`, A (`rules`) and B (`rules_people3`). Answers read with `run.read_answers` and
  `run.state_of`, as in `benchmark-4/run_rules.py`.
- Validation: `benchmark-4-val/results/<model>/answers.jsonl`, configurations `single` and A. Answers read as in
  `benchmark-4-val/run_val_rules.py`.
- Annotations: column `labels` (span text, start, end) of `benchmark-1-2/data/test.csv` and
  `rules-unseen/data/val.csv`; fields as in `benchmark-1-2/fields.yml`.
- Fields: the 26 short fields. The two long texts are left out: their measure in the benchmark is the dispersion of
  the text, and their correspondence with a labelled span is a different question.

Every file is read only; the scripts of the benchmarks are imported, never changed.

## Comparisons and denominators

- Comparisons, as in the original reports: test `single` vs A, `single` vs B, A vs B; validation `single` vs A.
- Reports: those with all 10 repetitions valid in both configurations compared (`complete_in`), as in the reports.
  Today 108 in every comparison; the script prints the number and stops if it differs from the original report.
- Unit: the answer of one report, field and repetition, given by the node that holds the field in that configuration
  (`node_of`).
- Expected answers: 108 × 26 × 10 = 28,080 per configuration and model; checked by the script.

## Coverage classes

- Classes covered, missed and unlabelled, computed by the code of `benchmark-4/empties.py` (test, A and B) and of
  `run_val_rules.classes` (validation, A), imported.
- In a comparison with `single`, every pair takes the class of the graph it is compared with.
- A vs B, two analyses: all pairs together; and, per class, only the pairs that have the same class in A and B. A
  table of transitions counts the pairs by class in A × class in B (how many gain or lose coverage from A to B).
- Control: the script must find again test A 1,577 / 130 / 1,101, test B 1,568 / 139 / 1,101, validation A
  1,638 / 109 / 1,061 (covered / missed / unlabelled), or stop.

## Annotated items

### Single-value fields (text, date, amount)

- The field is one annotated item. Every labelled mention is an accepted value; an answer corresponds when it
  matches any of them, as the coverage rule "any labelled value".
- Some pairs have mentions with different values. Results are given on all labelled pairs and, apart, on the pairs
  whose mentions all have one value after the normalization of the field (`run.value`). By text normalization the
  pairs with one value are, on test, text 772, date 145, amount 364; on validation 806, 146, 382. The script
  prints the exact numbers with the normalization of each field.

### List fields (trustee_name, trustee_title, named_donor, named_employee, event_name, project_name)

1. Mentions equal after `run.norm_text` are joined automatically.
2. Candidate equivalences: the pairs of remaining distinct mentions of the same report and field that the lenient
   criterion judges the same. Counted before this protocol: test 146 pairs (trustee_name 119, trustee_title 23,
   event_name 3, named_donor 1), validation 86 (trustee_name 63, trustee_title 18, project_name 3, event_name 2).
3. Every candidate is read by hand and marked same or different in `list_equivalences.csv`, before any answer of a
   model is read. Only pairs marked same are joined. Because the relation need not be transitive, a group is formed
   only by pairs marked same, and a group with two members marked different is reported and left split.
4. The set of annotated items is the same for the strict and the lenient criterion.

### Returned items

The answer string for a single-value field; the distinct normalized strings of the list for a list field (as
`run.value`). Empty strings are not items.

## Criterion

Base: `context-test/recognition.py`, version 4, imported read-only; md5 `5d93779878661dc10d19aba6373cfaf1`,
checked by the script.

### Strict criterion (main)

An item corresponds to an annotated value when, after normalization, they are equal:
- text and lists: same `run.norm_text`;
- amounts: same numeric value with the same sign (`12,345` and `12345.00` are equal). The value of the answer and its
  sign come from `run.norm_amount` (minus, brackets, "deficit"). The sign of the label comes from `run.norm_amount` of
  the span, and is also negative when the report has the span in brackets or a minus right before it: 5 labels on
  test and 3 on validation, listed in `out.txt`;
- dates: the same date, when both are full dates in the formats of `range-measure/range_measure.py` (`full_date`);
  otherwise same `run.norm_text`.

### Lenient criterion (sensitivity)

Strict, or accepted by `recognition.same` (version 4): one letter of difference from OCR, a whole line of a label on
more lines, containment of at least half the words, surname and initial for people, postal codes with the
characters OCR confuses. For amounts, the same digits (this accepts "570.584" for "570,584", an OCR point read as a
decimal separator) and, in addition to version 4, the same sign.

Amounts with the same value or digits and a different sign are counted apart, in both criteria.

### One to one

For every answer, a bipartite graph between returned items and annotated items, with an edge where the criterion
holds; the maximum matching is taken. No returned item counts for two annotated items, and no annotated item for two
returned items.

## Measures

On labelled pairs (covered and missed), for every answer, with each criterion:
- recall: annotated items matched / annotated items (0 or 1 for single-value fields);
- support: returned items matched / returned items (answers with at least one item);
- lists: complete (every annotated item matched) and exact (every annotated item matched and no returned item
  without match);
- returned items without match, split by whether the item text (normalized, spaces removed) occurs in the report
  after `clean.py`. They are never called errors;
- empty answer: `run.value == ""`, the definition of `empties.py`;
- amounts with a different sign.

Recall and support are reported apart and never combined into one index.

On unlabelled pairs: only empty vs non-empty answers.

### Labels damaged by OCR

Measured where they can be recognized without judgment: date pairs with no labelled mention that is a full date,
and amount pairs with no labelled mention containing a digit. Results are given with and without these pairs, and
their number is printed. In text fields such labels cannot be recognized automatically: not measured.

### Aggregation

Two figures for every measure:
- per report: mean over the 10 repetitions of each report and field, then over the fields of the class in the
  report, then over the reports (as the per-report check of `empties.py`). Reports with no pair in the class are left
  out of that class, and their number is printed;
- pooled: the share over all the answers of the class together, as the shares of empty values of `empties.py`.

The two differ when reports have different numbers of pairs; both are reported.

Tables per class in `report.md`; per group and per field in `out.txt`.

## Statistics

Difference per report, configuration a minus configuration b. Mean difference with a 95% interval by paired
bootstrap over reports, `run.bootstrap` (4,000 resamples, `Random(0)`), as in the benchmarks. No test and no Holm
correction.

## Controls

The script stops at the first failure, before measuring.

1. Inputs untouched: md5 of every file read, before and after.
2. `recognition.py` has the md5 written above.
3. Denominators: 28,080 answers per configuration and model; complete reports as in the original reports; the pairs
   of the three classes add up to 2,808 per graph.
4. Reproduction: class counts above; shares of empty values and entropies per class of `benchmark-4/empties_out.txt`
   (test, A and B) and of the class table of `benchmark-4-val/results/<model>/report.md`; the tables "Empty values"
   of the reports of `benchmark-4/` and `benchmark-4-val/`.
5. Positive controls, on every labelled value: upper case; spaces and new lines collapsed; punctuation removed in
   text fields only (never in amounts and dates, where it can carry the sign or a separator); amounts with £, without
   thousands separators, with ".00", in brackets when negative; dates written in another format of the list; lists
   shuffled, with duplicates, in mixed case. Every variant must correspond with both criteria, and the recall of a
   list variant must be 1.
6. Negative controls: one digit changed; the value of the same field from another report; an amount with its sign
   reversed (must be rejected in every case); two annotated people with the same surname and one returned item (one
   match only); a returned item repeated (one match only). Shares rejected are printed per field. A value not rejected
   is not taken as a proven false acceptance, because the control does not guarantee that each altered value is a
   different value (the context test found the same bank written in two ways). In the context test version 4 did not
   reject 349 of 1,422 altered values (`context-test/criterion_check.md`).
7. `test_criterion.py` (stdlib `unittest`): hand-written cases for every rule, including the 8 labels whose sign is
   outside the span.
8. A second run gives identical files.

## Files

- `PROTOCOL.md`: this protocol.
- `list_candidates.py`: writes `list_candidates.csv`, the candidate equivalences of list mentions (model-free).
- `list_equivalences.csv`: the same pairs, read by hand (columns `same` and `note`).
- `criterion.py`: strict and lenient criterion and the matching, on top of `recognition.py`.
- `annotation_agreement.py`: reads, checks, measures; writes `out.txt` and `report.md`.
- `test_criterion.py`: unit tests.
- `out.txt`, `report.md`: written by `annotation_agreement.py` (controls and tables per group and per field; tables
  per comparison and class).

Commands, from this folder:

    python3 list_candidates.py          # list_candidates.csv (about 10 seconds)
    python3 test_criterion.py           # 21 unit tests
    python3 annotation_agreement.py     # controls, then out.txt and report.md (about 4 minutes)

## Limits and their weight

| Limit | Weight |
|---|---|
| The annotations do not mark every value: returned items without match and unlabelled pairs can hold true values | Restricts the conclusion: the measure is correspondence with the annotations, not accuracy |
| The lenient criterion accepts altered text values not rejected by the control | Restricts the lenient figures for text; the strict criterion is the main one |
| Labels damaged by OCR | Measured for dates and amounts (with and without them); not measured for text |
| List equivalences are judged by hand | Low: the file is published and every judgment can be checked |
| The analysis was decided after the results of the benchmarks | Low: declared, exploratory, no test |

## Out of scope

The crossing of stability and correspondence ("stable and wrong"), left to `response-disagreement/`; the long texts.

## Changes

- 14 December 2026, before any answer was read. `list_candidates.py` added; it gives the 232 candidates counted
  above (test 146, validation 86), the same file in two runs. Read by hand in `list_equivalences.csv`: 201 same
  (test 127, validation 74), 31 different (test 19, validation 12); no pair marked different falls inside a group
  joined by pairs marked same. Rules used:
  - people: same when surname and given names or initials agree, allowing OCR errors and honorifics; a surname alone
    is the same person when the report has only one person with that surname; different when the report lists both
    names as two people, or when two people share the surname and the mention cannot be assigned (Canfield, report
    e3cff74c);
  - roles: same when the words differ only by OCR, spacing, punctuation, an article or an honorific (Hon.,
    Honorary), or when one label is a cut piece of the other; different when a word names another role or qualifies
    it (Bookings, Company, Managing, Association, Elected, retired), or when a
    label joins two roles ("Chairman, Trustee");
  - events, projects, donors: same for plural, article, spelling and legal suffix (Ltd), or a cut piece of the same
    name.
  Doubtful pairs were checked in the text of the report; the reason is in the column `note`.
- 14 December 2026, after the review of `list_equivalences.csv` (approved by the reviewer), before any answer was
  measured. Precaution asked by the reviewer: two annotated items judged different by hand must not be joined again by
  the lenient criterion. Rule: when a returned item corresponds by the strict criterion to an item, its lenient edges
  to the items judged different from that one are taken away; the number taken away is printed. Control (required):
  for each of the 31 pairs judged different, each mention returned alone matches only its own item, with both
  criteria.
- 14 December 2026, before any answer was measured, approved by the reviewer. The positive control "punctuation
  removed" is no longer required; it becomes a robustness check, with the number of variants and every failure
  printed in `out.txt`. All the other positive controls stay required. Two attempts were made: replacing each
  punctuation mark with a space made 48 variants fail the lenient criterion; taking it away, as the control of the
  context test does (`context-test/test_context.py`, `check_criterion`), made 32 fail. The second is the one kept. The
  32 failures are names of people (one is a role label unreadable by OCR): version 4 finds the surname by cutting the
  name at the first comma or bracket, so without punctuation the letters after the name, or a word as "Rev'd" written
  "Revd", are read as surname or initial ("Joseph Houri BA(Hons) AFA" becomes "Joseph Houri BAHons AFA", "L.A.Usher"
  becomes "LAUsher"). Version 4 is kept unchanged and no field is left out of the analysis. The strict criterion
  compares `run.norm_text`, which keeps the point, the slash and the hyphen, so this variant was never required of it;
  its failures are counted too.
- 14 December 2026, same run of the controls, before any answer was measured. The required control "amount with its
  sign reversed" stopped on a label "0.00" (report 3aef675f, cash in hand, both years): zero has no sign, and
  `run.norm_amount` gives "0" for "-0". Labels equal to zero are left out of that control and counted in `out.txt`.

## Run

14 December 2026, after the changes above. Unit tests: 21, all passed. `annotation_agreement.py`: every required
control passed; two runs gave identical files (md5 `out.txt` f9dd200e062d46e447288d8aadce0f86, `report.md`
ecba93a5e1883a09e4cecefbc2b259d1); the md5 of every file of the folders read was the same before and after.

## Published copy

This folder is a copy of `annotation-agreement/` of the working project, with the folder names of the paper
(`benchmark-1-2/`, `benchmark-4/`, `benchmark-4-val/`); the snapshot of the folders read also skips the locks the
scripts make at every start. Run here on 14 December 2026: 21 unit tests passed, `list_candidates.csv` identical, and
two runs of `annotation_agreement.py` gave `out.txt` and `report.md` byte-identical to those of the working project.

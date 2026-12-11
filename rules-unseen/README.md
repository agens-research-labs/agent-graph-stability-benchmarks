# Keyword rules on unseen reports

Model-free check (9 December 2026). The keyword rules of `benchmark-4/` (`benchmark-4/utilities/rules.py`) were written
and corrected by reading the 108 reports of the test part of RealKIE charities, the reports of the benchmark. Their
coverage on those reports, 1,577 labelled pairs out of 1,707 with graph A, may therefore be fitted to them. This check
applies the same rules, unchanged, to the other two parts of the dataset, train and val, which were never used to write
them.

## Data

The train and val parts of RealKIE charities (CC-BY-NC 4.0), from the public bucket given in the RealKIE repository
(`s3://project-fruitfly/charities/`, endpoint `https://s3.us-east-2.wasabisys.com`), downloaded on 9 December 2026:

| File | Reports | Size | Check |
|---|---|---|---|
| `data/val.csv` | 108 | 4,300,284 bytes | md5 `25bd41cb33da365bf369541365c1206a`, equal to the ETag of the bucket |
| `data/train.csv` | 322 | 11,866,889 bytes | sha256 `e870ce510485c4ae73ddee533fcceb56a130d551e577682e8b1aa6cbc3de17c2` (the ETag of a multipart upload is not an md5) |

The `test.csv` of the same bucket is byte for byte the file of the benchmark (`benchmark-1-2/data/test.csv`, md5
`5e465b62a17740351321ba6270cf5fa6`). No report of train or val is also in test, and every label of train and val is a
field of `fields.yml`.

## Method

Fixed before the run: the rules are applied as they are, and they are not corrected after seeing these results.

For every report and every short field (26), with graph A (`rules`, one agent for people) and graph B
(`rules_people3`, people split into examiner, trustees and others), the pair of report and field is covered when the
labelled value is in the lines the agent of the field receives (any labelled value for single-value fields, all of them
for list fields), missed when it is labelled and not in those lines, unlabelled when the report has no labelled value.
This is the classification of `benchmark-4/empties.py`, with the same normalisation of the text. The script also gives
the median share of the report's lines that each agent receives, since a rule that took every line would cover every
value.

Check of the code: on test the script gives again 1,577 and 1,568 covered pairs out of 1,707, the numbers of
`benchmark-4/empties_out.txt`; otherwise it stops.

Run: `python3 rules_unseen.py > out.txt` (a few seconds; imports `benchmark-4/run_rules.py`, `benchmark-4/utilities/rules.py`
and `benchmark-1-2/utilities/clean.py` read-only).

## Results (`out.txt`)

| Part | Reports | Labelled pairs | Covered, graph A | Covered, graph B |
|---|---|---|---|---|
| test (used to write the rules) | 108 | 1,707 | 1,577 (92.4%) | 1,568 (91.9%) |
| val | 108 | 1,747 | 1,638 (93.8%) | 1,626 (93.1%) |
| train | 322 | 5,098 | 4,690 (92.0%) | 4,644 (91.1%) |

The share of the report each agent receives is the same in the three parts (median: addresses 3 to 4%, identity 10%,
finances 13%, people 37%, texts 24 to 26%).

The coverage of the rules on reports never used to write them is the same as on the reports of the benchmark: the
difference is within 1.4 points in both graphs. Per field the pattern is also the same: the lowest coverage is in the
trustee names (67 to 77%), in the examination date (80 to 87%) and in the rare fields (donors, employees, events and
projects, 3 to 25 labelled pairs per part).

## Limits

- Train and val were never in this project before 9 December 2026. Whether the authors of the rules had ever read
  reports of those parts cannot be checked.
- Coverage says only that the value is in the agent's lines, not that the agent answers it; the agents were not run on
  train and val.
- The labels of train and val have the same errors as those of test (notes, section 8); they are all kept.

## Coverage cross-check

For each annotated short field, the script also reconstructs the agent input using the utility's
section order, headers and empty-section fallback. It compares coverage with the original union
of selected lines and stops on any disagreement. The line-share statistic still counts each line once.

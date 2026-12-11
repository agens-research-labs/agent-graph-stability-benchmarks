# Split line test

a-graph: a-graph 0.14.0. Prompt of split: v4, the same for every model. Reports: 108 of 108. Repetitions: 3. Protocol: PROTOCOL.md. Variant: reasoning medium instead of low, everything else as in report.md.

Found: the field labelled in the report, and at least one labelled line given. Coverage: labelled lines given / labelled lines. Empty: no line given for a labelled field. Shares over the pairs of report and repetition; intervals at 95% by bootstrap over the reports (2000 draws, seed 20261130).

Classes of the lines given for a labelled field, each line in the first class it fits: labelled; same value (a labelled value of the field of the same report, on a line not labelled for it); years (six fields of finances only: the line with the years of the columns); other field (labelled for another field); near (at most 2 lines from a labelled line of the field); other. Distance: from the nearest labelled line of the field, for the lines not labelled. Numbers that are not lines of the report are counted apart.

## gpt-oss-20b-cloud

Runs completed: 324/324. Reports with all the repetitions: 108/108. Reports never completed: 0. Failed attempts: 3 model. Mean seconds per run: 31. Answers with no line for any of the 28 fields: 3/324.

### Each field

| Field | Pairs | Found | Coverage | Empty |
|---|---|---|---|---|
| charity_name | 318 | 96% (92–99%) | 6% | 0% (0–1%) |
| charity_registered_number | 297 | 99% (97–100%) | 39% | 0% (0–0%) |
| company_number | 63 | 86% (71–98%) | 28% | 3% (0–10%) |
| year_ended | 315 | 97% (93–99%) | 8% | 0% (0–0%) |
| bank_name | 153 | 93% (88–98%) | 83% | 0% (0–0%) |
| principal_office_street_address | 258 | 91% (86–96%) | 58% | 0% (0–1%) |
| principal_office_city | 258 | 86% (79–92%) | 44% | 0% (0–0%) |
| principal_office_postal_code | 255 | 89% (84–95%) | 68% | 1% (0–4%) |
| independent_examiner_street_address | 252 | 92% (88–96%) | 40% | 2% (0–4%) |
| independent_examiner_city | 258 | 87% (81–93%) | 28% | 4% (1–9%) |
| independent_examiner_postal_code | 243 | 91% (86–95%) | 46% | 1% (0–3%) |
| trustee_name | 291 | 96% (92–99%) | 65% | 2% (0–4%) |
| trustee_title | 240 | 84% (76–90%) | 52% | 8% (4–12%) |
| independent_examiner_name | 249 | 79% (71–86%) | 47% | 1% (0–2%) |
| independent_examiner_company | 198 | 82% (74–88%) | 36% | 4% (1–7%) |
| examination_date | 228 | 78% (69–85%) | 69% | 11% (6–18%) |
| named_donor | 12 | 58% (8–100%) | 33% | 25% (0–50%) |
| named_employee | 9 | 89% (67–100%) | 65% | 11% (0–33%) |
| cash_in_hand_current_year_end | 243 | 82% (74–89%) | 67% | 1% (0–3%) |
| cash_in_hand_previous_year_end | 234 | 68% (59–76%) | 55% | 3% (1–6%) |
| net_assets_current_year_end | 207 | 75% (66–85%) | 65% | 1% (0–4%) |
| net_assets_previous_year_end | 207 | 71% (61–80%) | 64% | 2% (0–4%) |
| net_income_current_year_end | 138 | 70% (57–81%) | 57% | 2% (0–4%) |
| net_income_previous_year_end | 135 | 67% (55–78%) | 51% | 4% (1–7%) |
| event_name | 36 | 83% (64–97%) | 61% | 0% (0–0%) |
| project_name | 24 | 62% (33–92%) | 51% | 8% (0–21%) |
| objectives_and_activities | 261 | 98% (95–100%) | 83% | 1% (0–3%) |
| accounting_basis | 189 | 74% (63–84%) | 43% | 6% (2–12%) |

### Classes of the lines given, labelled fields

| Group | Lines | labelled | same value | years | other field | near | other | Out of the report | Distance 1 | 2 | 3-5 | >5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| identity | 1160 | 96% (94–97%) | 1% (0–2%) | 0% (0–0%) | 0% (0–1%) | 2% (1–3%) | 1% (1–2%) | 0 | 42% | 4% | 4% | 50% |
| addresses | 1812 | 83% (79–87%) | 2% (1–3%) | 0% (0–0%) | 12% (9–14%) | 1% (0–2%) | 2% (1–4%) | 0 | 42% | 17% | 12% | 29% |
| people | 4393 | 82% (79–86%) | 1% (1–2%) | 0% (0–0%) | 8% (6–10%) | 4% (3–5%) | 5% (2–7%) | 0 | 31% | 11% | 19% | 39% |
| finances | 2233 | 38% (35–42%) | 4% (3–5%) | 27% (22–31%) | 2% (1–4%) | 10% (8–13%) | 19% (14–25%) | 0 | 15% | 5% | 13% | 66% |
| texts | 507 | 25% (15–34%) | 11% (2–23%) | 0% (0–0%) | 2% (0–4%) | 14% (8–20%) | 49% (40–61%) | 0 | 10% | 10% | 22% | 58% |
| all short | 10105 | 71% (69–74%) | 2% (2–3%) | 6% (5–7%) | 6% (5–7%) | 5% (4–6%) | 9% (7–12%) | 0 | 22% | 8% | 16% | 54% |
| long texts | 3973 | 49% (44–55%) | 0% (0–0%) | 0% (0–0%) | 1% (1–2%) | 18% (17–20%) | 31% (25–36%) | 0 | 24% | 13% | 19% | 44% |

### Lines given for fields not labelled in the report

| Group | Pairs | With lines | Lines | years | other field | other |
|---|---|---|---|---|---|---|
| identity | 474 | 86 | 109 | 0% | 18% | 82% |
| addresses | 420 | 92 | 126 | 0% | 33% | 67% |
| people | 1041 | 283 | 1256 | 0% | 14% | 86% |
| finances | 780 | 536 | 1049 | 26% | 4% | 71% |
| texts | 588 | 177 | 1055 | 0% | 1% | 99% |
| all short | 3303 | 1174 | 3595 | 7% | 8% | 85% |
| long texts | 198 | 100 | 665 | 0% | 3% | 97% |

### Overlap between repetitions

Lines given in both / lines given in either, for each pair of repetitions of the reports with all the repetitions, mean over the pairs (a pair where neither gives a line counts 1).

| Group | Overlap |
|---|---|
| identity | 0.84 |
| addresses | 0.76 |
| people | 0.73 |
| finances | 0.58 |
| texts | 0.63 |
| all short | 0.65 |
| long texts | 0.73 |

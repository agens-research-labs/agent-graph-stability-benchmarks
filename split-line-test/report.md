# Split line test

a-graph: a-graph 0.14.0. Prompt of split: v4, the same for every model. Reports: 108 of 108. Repetitions: 3. Protocol: PROTOCOL.md.

Found: the field labelled in the report, and at least one labelled line given. Coverage: labelled lines given / labelled lines. Empty: no line given for a labelled field. Shares over the pairs of report and repetition; intervals at 95% by bootstrap over the reports (2000 draws, seed 20261130).

Classes of the lines given for a labelled field, each line in the first class it fits: labelled; same value (a labelled value of the field of the same report, on a line not labelled for it); years (six fields of finances only: the line with the years of the columns); other field (labelled for another field); near (at most 2 lines from a labelled line of the field); other. Distance: from the nearest labelled line of the field, for the lines not labelled. Numbers that are not lines of the report are counted apart.

## gpt-oss-20b-cloud

Runs completed: 283/324. Reports with all the repetitions: 76/108. Reports never completed: 2 (5adcca9b, ac146741). Failed attempts: 226 model. Mean seconds per run: 7. Answers with no line for any of the 28 fields: 64/283.

### Each field

| Field | Pairs | Found | Coverage | Empty |
|---|---|---|---|---|
| charity_name | 278 | 71% (64–78%) | 5% | 22% (16–28%) |
| charity_registered_number | 257 | 76% (70–82%) | 32% | 21% (15–27%) |
| company_number | 48 | 52% (36–67%) | 17% | 42% (28–57%) |
| year_ended | 275 | 76% (70–81%) | 7% | 21% (16–27%) |
| bank_name | 124 | 72% (62–82%) | 63% | 22% (14–31%) |
| principal_office_street_address | 221 | 62% (53–69%) | 38% | 20% (15–26%) |
| principal_office_city | 221 | 56% (47–64%) | 29% | 22% (16–28%) |
| principal_office_postal_code | 219 | 66% (59–74%) | 52% | 22% (16–28%) |
| independent_examiner_street_address | 214 | 61% (53–69%) | 26% | 27% (20–35%) |
| independent_examiner_city | 220 | 57% (48–66%) | 18% | 31% (23–39%) |
| independent_examiner_postal_code | 205 | 63% (55–71%) | 32% | 28% (21–36%) |
| trustee_name | 252 | 75% (68–82%) | 49% | 23% (17–29%) |
| trustee_title | 206 | 60% (51–68%) | 38% | 33% (26–41%) |
| independent_examiner_name | 219 | 65% (56–73%) | 38% | 24% (18–32%) |
| independent_examiner_company | 160 | 61% (52–70%) | 27% | 28% (20–37%) |
| examination_date | 200 | 52% (42–61%) | 46% | 33% (25–41%) |
| named_donor | 4 | 0% (0–0%) | 0% | 100% (100–100%) |
| named_employee | 9 | 22% (0–33%) | 17% | 67% (33–100%) |
| cash_in_hand_current_year_end | 205 | 63% (54–72%) | 52% | 24% (18–32%) |
| cash_in_hand_previous_year_end | 196 | 38% (30–46%) | 31% | 29% (21–37%) |
| net_assets_current_year_end | 172 | 57% (47–66%) | 49% | 25% (17–33%) |
| net_assets_previous_year_end | 172 | 47% (37–56%) | 41% | 26% (18–35%) |
| net_income_current_year_end | 108 | 53% (40–65%) | 42% | 30% (21–39%) |
| net_income_previous_year_end | 105 | 48% (36–59%) | 35% | 30% (21–40%) |
| event_name | 29 | 31% (11–55%) | 17% | 52% (31–73%) |
| project_name | 21 | 5% (0–16%) | 12% | 86% (65–100%) |
| objectives_and_activities | 222 | 77% (70–83%) | 63% | 21% (15–27%) |
| accounting_basis | 158 | 55% (43–66%) | 41% | 28% (19–38%) |

### Classes of the lines given, labelled fields

| Group | Lines | labelled | same value | years | other field | near | other | Out of the report | Distance 1 | 2 | 3-5 | >5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| identity | 1270 | 58% (34–92%) | 0% (0–1%) | 0% (0–0%) | 4% (1–6%) | 5% (3–6%) | 33% (2–55%) | 0 | 10% | 5% | 13% | 72% |
| addresses | 1205 | 72% (67–76%) | 2% (1–4%) | 0% (0–0%) | 21% (17–25%) | 2% (1–3%) | 3% (1–6%) | 0 | 41% | 15% | 13% | 31% |
| people | 4288 | 48% (26–82%) | 1% (0–1%) | 0% (0–0%) | 10% (8–12%) | 3% (2–6%) | 37% (3–60%) | 0 | 8% | 3% | 5% | 84% |
| finances | 1212 | 41% (35–46%) | 11% (8–14%) | 2% (1–4%) | 1% (0–3%) | 27% (24–31%) | 17% (12–23%) | 0 | 42% | 13% | 18% | 27% |
| texts | 124 | 20% (7–35%) | 14% (0–37%) | 0% (0–0%) | 1% (0–3%) | 19% (9–28%) | 47% (35–60%) | 0 | 12% | 11% | 26% | 51% |
| all short | 8099 | 52% (36–72%) | 3% (2–4%) | 0% (0–1%) | 10% (8–11%) | 7% (5–10%) | 29% (7–48%) | 0 | 18% | 6% | 10% | 66% |
| long texts | 4341 | 30% (22–41%) | 0% (0–0%) | 0% (0–0%) | 4% (2–6%) | 12% (9–15%) | 54% (42–64%) | 474 | 11% | 6% | 9% | 74% |

### Lines given for fields not labelled in the report

| Group | Pairs | With lines | Lines | years | other field | other |
|---|---|---|---|---|---|---|
| identity | 433 | 63 | 77 | 0% | 40% | 60% |
| addresses | 398 | 71 | 103 | 0% | 45% | 55% |
| people | 931 | 115 | 321 | 0% | 25% | 75% |
| finances | 740 | 350 | 712 | 4% | 4% | 92% |
| texts | 516 | 38 | 525 | 0% | 3% | 97% |
| all short | 3018 | 637 | 1738 | 2% | 12% | 87% |
| long texts | 186 | 58 | 610 | 0% | 4% | 96% |

### Overlap between repetitions

Lines given in both / lines given in either, for each pair of repetitions of the reports with all the repetitions, mean over the pairs (a pair where neither gives a line counts 1).

| Group | Overlap |
|---|---|
| identity | 0.63 |
| addresses | 0.61 |
| people | 0.58 |
| finances | 0.50 |
| texts | 0.87 |
| all short | 0.53 |
| long texts | 0.61 |

## gemma4-31b-cloud

Runs completed: 322/324. Reports with all the repetitions: 106/108. Reports never completed: 0. Failed attempts: 14 model. Mean seconds per run: 2. Answers with no line for any of the 28 fields: 6/322.

### Each field

| Field | Pairs | Found | Coverage | Empty |
|---|---|---|---|---|
| charity_name | 316 | 99% (97–100%) | 7% | 0% (0–0%) |
| charity_registered_number | 295 | 100% (100–100%) | 40% | 0% (0–0%) |
| company_number | 62 | 90% (76–100%) | 29% | 0% (0–0%) |
| year_ended | 313 | 98% (95–100%) | 8% | 0% (0–0%) |
| bank_name | 152 | 100% (100–100%) | 95% | 0% (0–0%) |
| principal_office_street_address | 256 | 98% (95–100%) | 66% | 1% (0–4%) |
| principal_office_city | 256 | 98% (95–100%) | 51% | 0% (0–0%) |
| principal_office_postal_code | 253 | 99% (98–100%) | 77% | 0% (0–0%) |
| independent_examiner_street_address | 251 | 100% (99–100%) | 44% | 0% (0–0%) |
| independent_examiner_city | 257 | 98% (96–100%) | 32% | 1% (0–4%) |
| independent_examiner_postal_code | 242 | 98% (95–100%) | 49% | 0% (0–0%) |
| trustee_name | 289 | 99% (97–100%) | 73% | 0% (0–0%) |
| trustee_title | 238 | 92% (86–97%) | 59% | 1% (0–2%) |
| independent_examiner_name | 247 | 94% (89–99%) | 59% | 4% (1–9%) |
| independent_examiner_company | 197 | 88% (81–95%) | 44% | 3% (0–8%) |
| examination_date | 227 | 85% (77–92%) | 75% | 10% (4–16%) |
| named_donor | 12 | 67% (25–100%) | 5% | 0% (0–0%) |
| named_employee | 8 | 100% (100–100%) | 90% | 0% (0–0%) |
| cash_in_hand_current_year_end | 241 | 89% (82–95%) | 75% | 0% (0–0%) |
| cash_in_hand_previous_year_end | 232 | 88% (81–95%) | 73% | 0% (0–0%) |
| net_assets_current_year_end | 205 | 86% (78–93%) | 76% | 0% (0–0%) |
| net_assets_previous_year_end | 205 | 81% (72–90%) | 72% | 0% (0–0%) |
| net_income_current_year_end | 137 | 78% (66–89%) | 69% | 0% (0–0%) |
| net_income_previous_year_end | 134 | 78% (65–89%) | 64% | 0% (0–0%) |
| event_name | 36 | 97% (92–100%) | 60% | 0% (0–0%) |
| project_name | 24 | 83% (58–100%) | 52% | 0% (0–0%) |
| objectives_and_activities | 259 | 99% (97–100%) | 88% | 0% (0–0%) |
| accounting_basis | 187 | 79% (69–89%) | 53% | 7% (2–13%) |

### Classes of the lines given, labelled fields

| Group | Lines | labelled | same value | years | other field | near | other | Out of the report | Distance 1 | 2 | 3-5 | >5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| identity | 1166 | 98% (97–100%) | 1% (0–2%) | 0% (0–0%) | 0% (0–0%) | 0% (0–1%) | 1% (0–2%) | 0 | 17% | 0% | 17% | 67% |
| addresses | 1725 | 98% (97–99%) | 0% (0–1%) | 0% (0–0%) | 1% (1–2%) | 0% (0–0%) | 0% (0–1%) | 0 | 62% | 0% | 9% | 29% |
| people | 4396 | 91% (88–95%) | 2% (1–3%) | 0% (0–0%) | 1% (0–2%) | 1% (0–2%) | 5% (2–8%) | 0 | 10% | 9% | 9% | 72% |
| finances | 2506 | 40% (37–43%) | 8% (5–10%) | 28% (24–33%) | 1% (0–2%) | 5% (3–7%) | 18% (13–23%) | 0 | 6% | 6% | 11% | 77% |
| texts | 412 | 30% (21–42%) | 10% (3–18%) | 0% (0–0%) | 3% (0–7%) | 3% (0–8%) | 54% (39–68%) | 0 | 5% | 3% | 13% | 79% |
| all short | 10205 | 78% (76–81%) | 3% (2–4%) | 7% (6–8%) | 1% (1–1%) | 2% (1–3%) | 9% (7–11%) | 0 | 8% | 6% | 11% | 75% |
| long texts | 4501 | 48% (42–56%) | 0% (0–0%) | 0% (0–0%) | 1% (0–3%) | 11% (10–14%) | 39% (31–45%) | 0 | 13% | 9% | 15% | 63% |

### Lines given for fields not labelled in the report

| Group | Pairs | With lines | Lines | years | other field | other |
|---|---|---|---|---|---|---|
| identity | 472 | 61 | 91 | 0% | 0% | 100% |
| addresses | 417 | 71 | 78 | 0% | 24% | 76% |
| people | 1036 | 279 | 652 | 0% | 17% | 83% |
| finances | 778 | 603 | 1288 | 29% | 4% | 68% |
| texts | 584 | 213 | 727 | 0% | 2% | 98% |
| all short | 3287 | 1227 | 2836 | 13% | 7% | 80% |
| long texts | 198 | 86 | 490 | 0% | 1% | 99% |

### Overlap between repetitions

Lines given in both / lines given in either, for each pair of repetitions of the reports with all the repetitions, mean over the pairs (a pair where neither gives a line counts 1).

| Group | Overlap |
|---|---|
| identity | 0.99 |
| addresses | 0.97 |
| people | 0.94 |
| finances | 0.90 |
| texts | 0.87 |
| all short | 0.92 |
| long texts | 0.93 |

## haiku-5.5-cloud

Runs completed: 324/324. Reports with all the repetitions: 108/108. Reports never completed: 0. Failed attempts: 0. Mean seconds per run: 3. Answers with no line for any of the 28 fields: 3/324.

### Each field

| Field | Pairs | Found | Coverage | Empty |
|---|---|---|---|---|
| charity_name | 318 | 94% (90–98%) | 18% | 1% (0–3%) |
| charity_registered_number | 297 | 99% (96–100%) | 51% | 0% (0–0%) |
| company_number | 63 | 89% (75–100%) | 37% | 2% (0–5%) |
| year_ended | 315 | 90% (84–95%) | 14% | 0% (0–0%) |
| bank_name | 153 | 100% (100–100%) | 93% | 0% (0–0%) |
| principal_office_street_address | 258 | 97% (93–100%) | 77% | 2% (0–5%) |
| principal_office_city | 258 | 93% (88–97%) | 56% | 3% (0–7%) |
| principal_office_postal_code | 255 | 95% (90–98%) | 77% | 3% (0–7%) |
| independent_examiner_street_address | 252 | 99% (97–100%) | 54% | 0% (0–1%) |
| independent_examiner_city | 258 | 97% (93–99%) | 40% | 1% (0–2%) |
| independent_examiner_postal_code | 243 | 100% (99–100%) | 60% | 0% (0–1%) |
| trustee_name | 291 | 96% (91–99%) | 68% | 3% (0–7%) |
| trustee_title | 240 | 86% (79–93%) | 61% | 6% (2–10%) |
| independent_examiner_name | 249 | 98% (95–100%) | 80% | 1% (0–2%) |
| independent_examiner_company | 198 | 96% (91–99%) | 62% | 0% (0–0%) |
| examination_date | 228 | 91% (85–97%) | 85% | 1% (0–4%) |
| named_donor | 12 | 50% (0–100%) | 57% | 33% (0–75%) |
| named_employee | 9 | 67% (0–100%) | 38% | 33% (0–100%) |
| cash_in_hand_current_year_end | 243 | 93% (87–98%) | 83% | 0% (0–0%) |
| cash_in_hand_previous_year_end | 234 | 89% (82–95%) | 81% | 0% (0–0%) |
| net_assets_current_year_end | 207 | 82% (73–90%) | 73% | 0% (0–0%) |
| net_assets_previous_year_end | 207 | 80% (71–88%) | 74% | 0% (0–0%) |
| net_income_current_year_end | 138 | 86% (76–96%) | 79% | 0% (0–0%) |
| net_income_previous_year_end | 135 | 78% (65–88%) | 66% | 0% (0–0%) |
| event_name | 36 | 78% (56–94%) | 59% | 8% (0–22%) |
| project_name | 24 | 42% (17–67%) | 39% | 12% (0–29%) |
| objectives_and_activities | 261 | 98% (94–100%) | 91% | 0% (0–0%) |
| accounting_basis | 189 | 85% (76–93%) | 78% | 4% (1–8%) |

### Classes of the lines given, labelled fields

| Group | Lines | labelled | same value | years | other field | near | other | Out of the report | Distance 1 | 2 | 3-5 | >5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| identity | 2441 | 84% (80–88%) | 1% (0–2%) | 0% (0–0%) | 2% (1–3%) | 7% (5–10%) | 5% (3–7%) | 0 | 42% | 11% | 15% | 32% |
| addresses | 2193 | 90% (87–93%) | 1% (0–2%) | 0% (0–0%) | 6% (4–8%) | 1% (0–2%) | 2% (1–4%) | 0 | 45% | 8% | 13% | 35% |
| people | 5111 | 82% (78–86%) | 2% (1–3%) | 0% (0–0%) | 6% (4–8%) | 5% (3–6%) | 6% (3–9%) | 0 | 33% | 9% | 13% | 44% |
| finances | 3648 | 30% (26–33%) | 23% (20–25%) | 11% (9–14%) | 2% (1–3%) | 7% (5–9%) | 28% (23–32%) | 2 | 8% | 7% | 15% | 70% |
| texts | 992 | 11% (7–17%) | 5% (2–10%) | 0% (0–0%) | 5% (2–8%) | 9% (5–15%) | 69% (60–77%) | 0 | 6% | 6% | 10% | 78% |
| all short | 14385 | 65% (62–69%) | 7% (6–8%) | 3% (2–4%) | 4% (3–5%) | 5% (4–6%) | 15% (12–18%) | 2 | 17% | 8% | 14% | 62% |
| long texts | 8565 | 31% (26–38%) | 0% (0–0%) | 0% (0–0%) | 3% (1–4%) | 8% (7–10%) | 58% (50–64%) | 0 | 7% | 5% | 10% | 78% |

### Lines given for fields not labelled in the report

| Group | Pairs | With lines | Lines | years | other field | other |
|---|---|---|---|---|---|---|
| identity | 474 | 72 | 186 | 0% | 2% | 98% |
| addresses | 420 | 98 | 160 | 0% | 12% | 88% |
| people | 1041 | 354 | 1059 | 0% | 24% | 76% |
| finances | 780 | 642 | 1841 | 11% | 5% | 84% |
| texts | 588 | 196 | 1531 | 0% | 1% | 99% |
| all short | 3303 | 1362 | 4777 | 4% | 8% | 88% |
| long texts | 198 | 106 | 1810 | 0% | 3% | 97% |

### Overlap between repetitions

Lines given in both / lines given in either, for each pair of repetitions of the reports with all the repetitions, mean over the pairs (a pair where neither gives a line counts 1).

| Group | Overlap |
|---|---|
| identity | 0.83 |
| addresses | 0.83 |
| people | 0.85 |
| finances | 0.62 |
| texts | 0.66 |
| all short | 0.70 |
| long texts | 0.74 |

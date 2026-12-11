# Context test

a-graph: a-graph 0.14.0. Criterion of recognition: version 2 (recognition.py). Protocol: PROTOCOL.md. Seed 20261128; up to 30 reports per field; windows 0, 1, 2, 5, 10 lines and the whole report; 3 repetitions.

Recognized, empty, wrong: share of the answers, mean over the reports of the field. CI: 95% bootstrap over the reports. Entropy: mean over the reports of the entropy of the answers of the repetitions (bits, Miller-Madow, values normalized as in the benchmark). Minimal context: the smallest window whose rate of recognition reaches 95% of the rate with the whole report; none when no window reaches it; undefined when the whole report gives 0. The rows "without the value" are the negative control: the window of 5 lines without the lines of the value, on the reports where the value is on no other line of it; there an answer should not be recognized.

## gpt-oss-20b-cloud

Runs completed: 12915/12915. Failed attempts: 79.

| Field | Reports | Window | Recognized | CI | Empty | Wrong | Entropy | Sign differs |
|---|---|---|---|---|---|---|---|---|
| charity_name | 30 | 0 | 81% | 69–91% | 18% | 1% | 0.309 | - |
| charity_name | 30 | 1 | 61% | 47–74% | 38% | 1% | 0.494 | - |
| charity_name | 30 | 2 | 79% | 66–90% | 14% | 7% | 0.339 | - |
| charity_name | 30 | 5 | 79% | 64–92% | 14% | 7% | 0.154 | - |
| charity_name | 30 | 10 | 79% | 68–90% | 18% | 3% | 0.386 | - |
| charity_name | 30 | whole | 99% | 97–100% | 0% | 1% | 0.077 | - |
| charity_name | 26 | 5 without the value | 4% | 0–12% | 85% | 12% | 0.045 | - |
| charity_registered_number | 30 | 0 | 96% | 88–100% | 4% | 0% | 0.039 | - |
| charity_registered_number | 30 | 1 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 2 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 5 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 10 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | whole | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 5 without the value | 0% | 0–0% | 93% | 7% | 0.000 | - |
| company_number | 21 | 0 | 41% | 21–62% | 59% | 0% | 0.110 | - |
| company_number | 21 | 1 | 76% | 60–90% | 22% | 2% | 0.221 | - |
| company_number | 21 | 2 | 78% | 60–94% | 22% | 0% | 0.110 | - |
| company_number | 21 | 5 | 84% | 71–95% | 14% | 2% | 0.276 | - |
| company_number | 21 | 10 | 73% | 56–89% | 21% | 6% | 0.166 | - |
| company_number | 21 | whole | 90% | 76–100% | 0% | 10% | 0.000 | - |
| company_number | 21 | 5 without the value | 0% | 0–0% | 86% | 14% | 0.000 | - |
| year_ended | 30 | 0 | 66% | 52–77% | 30% | 4% | 0.579 | - |
| year_ended | 30 | 1 | 64% | 49–79% | 32% | 3% | 0.378 | - |
| year_ended | 30 | 2 | 71% | 58–84% | 23% | 6% | 0.386 | - |
| year_ended | 30 | 5 | 80% | 67–92% | 16% | 4% | 0.193 | - |
| year_ended | 30 | 10 | 83% | 71–93% | 9% | 8% | 0.193 | - |
| year_ended | 30 | whole | 87% | 73–97% | 0% | 13% | 0.039 | - |
| year_ended | 27 | 5 without the value | 0% | 0–0% | 94% | 6% | 0.043 | - |
| bank_name | 30 | 0 | 80% | 67–91% | 7% | 13% | 0.270 | - |
| bank_name | 30 | 1 | 81% | 69–92% | 8% | 11% | 0.309 | - |
| bank_name | 30 | 2 | 81% | 69–92% | 9% | 10% | 0.270 | - |
| bank_name | 30 | 5 | 69% | 54–82% | 17% | 14% | 0.348 | - |
| bank_name | 30 | 10 | 56% | 42–69% | 31% | 13% | 0.541 | - |
| bank_name | 30 | whole | 82% | 69–93% | 0% | 18% | 0.116 | - |
| bank_name | 29 | 5 without the value | 0% | 0–0% | 78% | 22% | 0.320 | - |
| principal_office_street_address | 30 | 0 | 78% | 64–90% | 8% | 14% | 0.447 | - |
| principal_office_street_address | 30 | 1 | 88% | 76–97% | 2% | 10% | 0.270 | - |
| principal_office_street_address | 30 | 2 | 86% | 72–97% | 1% | 13% | 0.116 | - |
| principal_office_street_address | 30 | 5 | 87% | 73–97% | 0% | 13% | 0.193 | - |
| principal_office_street_address | 30 | 10 | 86% | 72–97% | 0% | 14% | 0.232 | - |
| principal_office_street_address | 30 | whole | 91% | 80–99% | 0% | 9% | 0.116 | - |
| principal_office_street_address | 29 | 5 without the value | 0% | 0–0% | 69% | 31% | 0.240 | - |
| principal_office_city | 30 | 0 | 63% | 49–77% | 23% | 13% | 0.610 | - |
| principal_office_city | 30 | 1 | 86% | 72–97% | 0% | 14% | 0.154 | - |
| principal_office_city | 30 | 2 | 83% | 70–97% | 0% | 17% | 0.193 | - |
| principal_office_city | 30 | 5 | 81% | 68–93% | 2% | 17% | 0.232 | - |
| principal_office_city | 30 | 10 | 80% | 63–93% | 0% | 20% | 0.193 | - |
| principal_office_city | 30 | whole | 84% | 71–97% | 0% | 16% | 0.154 | - |
| principal_office_city | 24 | 5 without the value | 10% | 3–18% | 68% | 22% | 0.483 | - |
| principal_office_postal_code | 30 | 0 | 70% | 58–82% | 27% | 3% | 0.494 | - |
| principal_office_postal_code | 30 | 1 | 92% | 86–98% | 8% | 0% | 0.193 | - |
| principal_office_postal_code | 30 | 2 | 96% | 89–100% | 1% | 3% | 0.107 | - |
| principal_office_postal_code | 30 | 5 | 94% | 87–100% | 2% | 3% | 0.116 | - |
| principal_office_postal_code | 30 | 10 | 98% | 94–100% | 0% | 2% | 0.116 | - |
| principal_office_postal_code | 30 | whole | 92% | 82–100% | 3% | 4% | 0.077 | - |
| principal_office_postal_code | 30 | 5 without the value | 0% | 0–0% | 86% | 14% | 0.116 | - |
| independent_examiner_street_address | 30 | 0 | 4% | 0–12% | 96% | 0% | 0.039 | - |
| independent_examiner_street_address | 30 | 1 | 29% | 16–44% | 58% | 13% | 0.524 | - |
| independent_examiner_street_address | 30 | 2 | 46% | 32–59% | 41% | 13% | 0.717 | - |
| independent_examiner_street_address | 30 | 5 | 71% | 57–84% | 14% | 14% | 0.524 | - |
| independent_examiner_street_address | 30 | 10 | 74% | 61–87% | 10% | 16% | 0.692 | - |
| independent_examiner_street_address | 30 | whole | 81% | 68–93% | 3% | 16% | 0.369 | - |
| independent_examiner_street_address | 30 | 5 without the value | 0% | 0–0% | 31% | 69% | 0.717 | - |
| independent_examiner_city | 30 | 0 | 3% | 0–9% | 97% | 0% | 0.077 | - |
| independent_examiner_city | 30 | 1 | 4% | 0–12% | 96% | 0% | 0.039 | - |
| independent_examiner_city | 30 | 2 | 22% | 9–37% | 77% | 1% | 0.116 | - |
| independent_examiner_city | 30 | 5 | 57% | 40–72% | 30% | 13% | 0.262 | - |
| independent_examiner_city | 30 | 10 | 59% | 42–74% | 23% | 18% | 0.408 | - |
| independent_examiner_city | 30 | whole | 73% | 57–88% | 6% | 21% | 0.223 | - |
| independent_examiner_city | 27 | 5 without the value | 6% | 1–12% | 65% | 28% | 0.616 | - |
| independent_examiner_postal_code | 30 | 0 | 0% | 0–0% | 98% | 2% | 0.039 | - |
| independent_examiner_postal_code | 30 | 1 | 3% | 0–9% | 96% | 1% | 0.116 | - |
| independent_examiner_postal_code | 30 | 2 | 4% | 0–12% | 93% | 2% | 0.077 | - |
| independent_examiner_postal_code | 30 | 5 | 59% | 44–72% | 36% | 6% | 0.502 | - |
| independent_examiner_postal_code | 30 | 10 | 92% | 83–98% | 7% | 1% | 0.232 | - |
| independent_examiner_postal_code | 30 | whole | 97% | 91–100% | 0% | 3% | 0.146 | - |
| independent_examiner_postal_code | 30 | 5 without the value | 0% | 0–0% | 84% | 16% | 0.270 | - |
| trustee_name | 30 | 0 | 97% | 91–100% | 2% | 1% | 0.077 | - |
| trustee_name | 30 | 1 | 89% | 77–98% | 11% | 0% | 0.185 | - |
| trustee_name | 30 | 2 | 90% | 80–98% | 9% | 1% | 0.193 | - |
| trustee_name | 30 | 5 | 81% | 69–92% | 11% | 8% | 0.447 | - |
| trustee_name | 30 | 10 | 76% | 61–89% | 20% | 4% | 0.232 | - |
| trustee_name | 30 | whole | 91% | 81–99% | 4% | 4% | 0.223 | - |
| trustee_name | 30 | 5 without the value | 0% | 0–0% | 24% | 76% | 0.469 | - |
| trustee_title | 30 | 0 | 54% | 39–70% | 43% | 2% | 0.425 | - |
| trustee_title | 30 | 1 | 72% | 59–84% | 21% | 7% | 0.348 | - |
| trustee_title | 30 | 2 | 76% | 59–90% | 19% | 6% | 0.223 | - |
| trustee_title | 30 | 5 | 74% | 59–88% | 20% | 6% | 0.477 | - |
| trustee_title | 30 | 10 | 66% | 49–81% | 28% | 7% | 0.408 | - |
| trustee_title | 30 | whole | 61% | 43–78% | 18% | 21% | 0.430 | - |
| trustee_title | 25 | 5 without the value | 0% | 0–0% | 64% | 36% | 0.268 | - |
| independent_examiner_name | 30 | 0 | 7% | 0–16% | 93% | 0% | 0.077 | - |
| independent_examiner_name | 30 | 1 | 43% | 29–58% | 56% | 1% | 0.563 | - |
| independent_examiner_name | 30 | 2 | 61% | 46–77% | 33% | 6% | 0.494 | - |
| independent_examiner_name | 30 | 5 | 64% | 50–79% | 28% | 8% | 0.502 | - |
| independent_examiner_name | 30 | 10 | 81% | 69–91% | 12% | 7% | 0.610 | - |
| independent_examiner_name | 30 | whole | 91% | 81–99% | 3% | 6% | 0.232 | - |
| independent_examiner_name | 27 | 5 without the value | 0% | 0–0% | 63% | 37% | 0.558 | - |
| independent_examiner_company | 30 | 0 | 19% | 9–30% | 76% | 6% | 0.386 | - |
| independent_examiner_company | 30 | 1 | 33% | 20–48% | 47% | 20% | 0.700 | - |
| independent_examiner_company | 30 | 2 | 39% | 26–53% | 44% | 17% | 0.584 | - |
| independent_examiner_company | 30 | 5 | 48% | 33–62% | 42% | 10% | 0.541 | - |
| independent_examiner_company | 30 | 10 | 63% | 48–79% | 28% | 9% | 0.369 | - |
| independent_examiner_company | 30 | whole | 79% | 66–90% | 3% | 18% | 0.348 | - |
| independent_examiner_company | 29 | 5 without the value | 1% | 0–3% | 70% | 29% | 0.440 | - |
| examination_date | 30 | 0 | 2% | 0–6% | 98% | 0% | 0.077 | - |
| examination_date | 30 | 1 | 21% | 9–34% | 79% | 0% | 0.193 | - |
| examination_date | 30 | 2 | 24% | 11–39% | 76% | 0% | 0.193 | - |
| examination_date | 30 | 5 | 47% | 31–62% | 53% | 0% | 0.270 | - |
| examination_date | 30 | 10 | 67% | 52–80% | 26% | 8% | 0.554 | - |
| examination_date | 30 | whole | 67% | 50–82% | 18% | 16% | 0.400 | - |
| examination_date | 30 | 5 without the value | 0% | 0–0% | 94% | 6% | 0.154 | - |
| named_donor | 4 | 0 | 50% | 0–100% | 50% | 0% | 0.000 | - |
| named_donor | 4 | 1 | 33% | 0–75% | 67% | 0% | 0.290 | - |
| named_donor | 4 | 2 | 33% | 0–75% | 67% | 0% | 0.290 | - |
| named_donor | 4 | 5 | 8% | 0–25% | 92% | 0% | 0.290 | - |
| named_donor | 4 | 10 | 17% | 0–50% | 83% | 0% | 0.290 | - |
| named_donor | 4 | whole | 50% | 0–100% | 17% | 33% | 1.323 | - |
| named_donor | 4 | 5 without the value | 0% | 0–0% | 100% | 0% | 0.000 | - |
| named_employee | 3 | 0 | 22% | 0–67% | 78% | 0% | 0.386 | - |
| named_employee | 3 | 1 | 0% | 0–0% | 67% | 33% | 0.000 | - |
| named_employee | 3 | 2 | 0% | 0–0% | 89% | 11% | 0.386 | - |
| named_employee | 3 | 5 | 0% | 0–0% | 78% | 22% | 0.772 | - |
| named_employee | 3 | 10 | 11% | 0–33% | 56% | 33% | 1.159 | - |
| named_employee | 3 | whole | 0% | 0–0% | 44% | 56% | 0.689 | - |
| named_employee | 3 | 5 without the value | 0% | 0–0% | 78% | 22% | 0.772 | - |
| cash_in_hand_current_year_end | 30 | 0 | 83% | 71–94% | 10% | 7% | 0.193 | 0 |
| cash_in_hand_current_year_end | 30 | 1 | 68% | 52–82% | 11% | 21% | 0.223 | 0 |
| cash_in_hand_current_year_end | 30 | 2 | 68% | 52–82% | 8% | 24% | 0.455 | 0 |
| cash_in_hand_current_year_end | 30 | 5 | 74% | 59–89% | 6% | 20% | 0.270 | 0 |
| cash_in_hand_current_year_end | 30 | 10 | 71% | 56–87% | 6% | 23% | 0.391 | 0 |
| cash_in_hand_current_year_end | 30 | whole | 84% | 71–97% | 0% | 16% | 0.107 | 0 |
| cash_in_hand_current_year_end | 26 | 5 without the value | 5% | 0–14% | 74% | 21% | 0.267 | 0 |
| cash_in_hand_previous_year_end | 30 | 0 | 70% | 56–83% | 18% | 12% | 0.455 | 0 |
| cash_in_hand_previous_year_end | 30 | 1 | 64% | 50–79% | 18% | 18% | 0.516 | 0 |
| cash_in_hand_previous_year_end | 30 | 2 | 68% | 52–82% | 10% | 22% | 0.301 | 0 |
| cash_in_hand_previous_year_end | 30 | 5 | 68% | 52–81% | 10% | 22% | 0.485 | 0 |
| cash_in_hand_previous_year_end | 30 | 10 | 74% | 59–89% | 2% | 23% | 0.223 | 0 |
| cash_in_hand_previous_year_end | 30 | whole | 83% | 70–94% | 0% | 17% | 0.077 | 0 |
| cash_in_hand_previous_year_end | 27 | 5 without the value | 0% | 0–0% | 85% | 15% | 0.043 | 0 |
| net_assets_current_year_end | 30 | 0 | 63% | 48–79% | 27% | 10% | 0.154 | 0 |
| net_assets_current_year_end | 30 | 1 | 72% | 58–84% | 19% | 9% | 0.455 | 0 |
| net_assets_current_year_end | 30 | 2 | 66% | 50–80% | 22% | 12% | 0.425 | 0 |
| net_assets_current_year_end | 30 | 5 | 76% | 62–88% | 13% | 11% | 0.309 | 0 |
| net_assets_current_year_end | 30 | 10 | 79% | 67–90% | 7% | 14% | 0.447 | 0 |
| net_assets_current_year_end | 30 | whole | 86% | 72–97% | 0% | 14% | 0.039 | 0 |
| net_assets_current_year_end | 7 | 5 without the value | 0% | 0–0% | 57% | 43% | 0.461 | 0 |
| net_assets_previous_year_end | 30 | 0 | 53% | 38–69% | 37% | 10% | 0.270 | 0 |
| net_assets_previous_year_end | 30 | 1 | 59% | 42–74% | 27% | 14% | 0.232 | 0 |
| net_assets_previous_year_end | 30 | 2 | 68% | 53–81% | 21% | 11% | 0.416 | 0 |
| net_assets_previous_year_end | 30 | 5 | 78% | 64–89% | 14% | 8% | 0.348 | 0 |
| net_assets_previous_year_end | 30 | 10 | 72% | 57–87% | 9% | 19% | 0.270 | 0 |
| net_assets_previous_year_end | 30 | whole | 90% | 79–99% | 0% | 10% | 0.107 | 0 |
| net_assets_previous_year_end | 10 | 5 without the value | 0% | 0–0% | 47% | 53% | 0.554 | 0 |
| net_income_current_year_end | 30 | 0 | 44% | 29–61% | 39% | 17% | 0.386 | 0 |
| net_income_current_year_end | 30 | 1 | 37% | 21–52% | 50% | 13% | 0.455 | 1 |
| net_income_current_year_end | 30 | 2 | 39% | 23–54% | 48% | 13% | 0.386 | 0 |
| net_income_current_year_end | 30 | 5 | 34% | 21–49% | 54% | 11% | 0.640 | 0 |
| net_income_current_year_end | 30 | 10 | 33% | 21–48% | 44% | 22% | 0.786 | 0 |
| net_income_current_year_end | 30 | whole | 60% | 43–77% | 2% | 38% | 0.232 | 0 |
| net_income_current_year_end | 20 | 5 without the value | 2% | 0–5% | 78% | 20% | 0.683 | 0 |
| net_income_previous_year_end | 30 | 0 | 30% | 16–44% | 50% | 20% | 0.463 | 0 |
| net_income_previous_year_end | 30 | 1 | 34% | 20–50% | 52% | 13% | 0.563 | 2 |
| net_income_previous_year_end | 30 | 2 | 30% | 17–44% | 53% | 17% | 0.610 | 0 |
| net_income_previous_year_end | 30 | 5 | 31% | 18–46% | 54% | 14% | 0.610 | 0 |
| net_income_previous_year_end | 30 | 10 | 42% | 27–58% | 32% | 26% | 0.662 | 0 |
| net_income_previous_year_end | 30 | whole | 60% | 43–77% | 6% | 34% | 0.416 | 1 |
| net_income_previous_year_end | 23 | 5 without the value | 0% | 0–0% | 72% | 28% | 0.432 | 0 |
| event_name | 12 | 0 | 78% | 56–94% | 22% | 0% | 0.386 | - |
| event_name | 12 | 1 | 86% | 67–100% | 8% | 6% | 0.483 | - |
| event_name | 12 | 2 | 86% | 67–100% | 14% | 0% | 0.290 | - |
| event_name | 12 | 5 | 78% | 58–94% | 17% | 6% | 0.903 | - |
| event_name | 12 | 10 | 81% | 61–97% | 0% | 19% | 1.192 | - |
| event_name | 12 | whole | 67% | 42–89% | 3% | 31% | 1.398 | - |
| event_name | 11 | 5 without the value | 0% | 0–0% | 27% | 73% | 1.008 | - |
| project_name | 8 | 0 | 21% | 4–46% | 79% | 0% | 0.435 | - |
| project_name | 8 | 1 | 38% | 8–67% | 58% | 4% | 0.403 | - |
| project_name | 8 | 2 | 29% | 8–50% | 67% | 4% | 0.693 | - |
| project_name | 8 | 5 | 42% | 12–75% | 54% | 4% | 0.693 | - |
| project_name | 8 | 10 | 29% | 4–62% | 38% | 33% | 1.209 | - |
| project_name | 8 | whole | 50% | 21–79% | 4% | 46% | 1.694 | - |
| project_name | 6 | 5 without the value | 0% | 0–0% | 61% | 39% | 0.537 | - |

Minimal context (lines above and below the value):

| Field | Minimal context |
|---|---|
| charity_name | none |
| charity_registered_number | 0 |
| company_number | none |
| year_ended | 10 |
| bank_name | 0 |
| principal_office_street_address | 1 |
| principal_office_city | 1 |
| principal_office_postal_code | 1 |
| independent_examiner_street_address | none |
| independent_examiner_city | none |
| independent_examiner_postal_code | 10 |
| trustee_name | 0 |
| trustee_title | 1 |
| independent_examiner_name | none |
| independent_examiner_company | none |
| examination_date | 10 |
| named_donor | 0 |
| named_employee | undefined |
| cash_in_hand_current_year_end | 0 |
| cash_in_hand_previous_year_end | none |
| net_assets_current_year_end | none |
| net_assets_previous_year_end | none |
| net_income_current_year_end | none |
| net_income_previous_year_end | none |
| event_name | 0 |
| project_name | none |

## gemma4-31b-cloud

Runs completed: 12915/12915. Failed attempts: 0.

| Field | Reports | Window | Recognized | CI | Empty | Wrong | Entropy | Sign differs |
|---|---|---|---|---|---|---|---|---|
| charity_name | 30 | 0 | 93% | 83–100% | 7% | 0% | 0.000 | - |
| charity_name | 30 | 1 | 97% | 90–100% | 3% | 0% | 0.039 | - |
| charity_name | 30 | 2 | 97% | 90–100% | 3% | 0% | 0.000 | - |
| charity_name | 30 | 5 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_name | 30 | 10 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_name | 30 | whole | 97% | 90–100% | 0% | 3% | 0.039 | - |
| charity_name | 26 | 5 without the value | 4% | 0–12% | 88% | 8% | 0.000 | - |
| charity_registered_number | 30 | 0 | 83% | 70–97% | 17% | 0% | 0.000 | - |
| charity_registered_number | 30 | 1 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 2 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 5 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 10 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | whole | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 5 without the value | 0% | 0–0% | 100% | 0% | 0.000 | - |
| company_number | 21 | 0 | 78% | 60–95% | 22% | 0% | 0.055 | - |
| company_number | 21 | 1 | 95% | 86–100% | 5% | 0% | 0.000 | - |
| company_number | 21 | 2 | 95% | 86–100% | 5% | 0% | 0.000 | - |
| company_number | 21 | 5 | 89% | 75–100% | 5% | 6% | 0.055 | - |
| company_number | 21 | 10 | 90% | 76–100% | 5% | 5% | 0.000 | - |
| company_number | 21 | whole | 95% | 86–100% | 0% | 5% | 0.000 | - |
| company_number | 21 | 5 without the value | 0% | 0–0% | 95% | 5% | 0.000 | - |
| year_ended | 30 | 0 | 90% | 80–100% | 7% | 3% | 0.000 | - |
| year_ended | 30 | 1 | 93% | 83–100% | 3% | 3% | 0.000 | - |
| year_ended | 30 | 2 | 90% | 80–100% | 3% | 7% | 0.000 | - |
| year_ended | 30 | 5 | 90% | 80–100% | 3% | 7% | 0.000 | - |
| year_ended | 30 | 10 | 90% | 80–100% | 3% | 7% | 0.000 | - |
| year_ended | 30 | whole | 87% | 73–97% | 0% | 13% | 0.000 | - |
| year_ended | 27 | 5 without the value | 0% | 0–0% | 89% | 11% | 0.000 | - |
| bank_name | 30 | 0 | 90% | 77–100% | 3% | 7% | 0.000 | - |
| bank_name | 30 | 1 | 90% | 77–100% | 0% | 10% | 0.000 | - |
| bank_name | 30 | 2 | 90% | 77–100% | 0% | 10% | 0.000 | - |
| bank_name | 30 | 5 | 83% | 70–97% | 7% | 10% | 0.000 | - |
| bank_name | 30 | 10 | 83% | 70–97% | 7% | 10% | 0.000 | - |
| bank_name | 30 | whole | 87% | 73–97% | 0% | 13% | 0.000 | - |
| bank_name | 29 | 5 without the value | 0% | 0–0% | 75% | 25% | 0.040 | - |
| principal_office_street_address | 30 | 0 | 87% | 73–97% | 3% | 10% | 0.039 | - |
| principal_office_street_address | 30 | 1 | 83% | 70–97% | 10% | 7% | 0.039 | - |
| principal_office_street_address | 30 | 2 | 90% | 77–100% | 3% | 7% | 0.077 | - |
| principal_office_street_address | 30 | 5 | 93% | 83–100% | 0% | 7% | 0.116 | - |
| principal_office_street_address | 30 | 10 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| principal_office_street_address | 30 | whole | 87% | 73–97% | 0% | 13% | 0.039 | - |
| principal_office_street_address | 29 | 5 without the value | 0% | 0–0% | 80% | 20% | 0.080 | - |
| principal_office_city | 30 | 0 | 44% | 28–62% | 46% | 10% | 0.077 | - |
| principal_office_city | 30 | 1 | 87% | 73–97% | 0% | 13% | 0.000 | - |
| principal_office_city | 30 | 2 | 87% | 73–97% | 0% | 13% | 0.039 | - |
| principal_office_city | 30 | 5 | 87% | 73–97% | 3% | 10% | 0.077 | - |
| principal_office_city | 30 | 10 | 87% | 73–97% | 0% | 13% | 0.039 | - |
| principal_office_city | 30 | whole | 87% | 73–97% | 0% | 13% | 0.077 | - |
| principal_office_city | 24 | 5 without the value | 0% | 0–0% | 100% | 0% | 0.000 | - |
| principal_office_postal_code | 30 | 0 | 27% | 10–43% | 73% | 0% | 0.000 | - |
| principal_office_postal_code | 30 | 1 | 92% | 82–100% | 8% | 0% | 0.039 | - |
| principal_office_postal_code | 30 | 2 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| principal_office_postal_code | 30 | 5 | 97% | 90–100% | 3% | 0% | 0.000 | - |
| principal_office_postal_code | 30 | 10 | 98% | 93–100% | 2% | 0% | 0.039 | - |
| principal_office_postal_code | 30 | whole | 97% | 90–100% | 0% | 3% | 0.039 | - |
| principal_office_postal_code | 30 | 5 without the value | 0% | 0–0% | 96% | 4% | 0.039 | - |
| independent_examiner_street_address | 30 | 0 | 23% | 10–40% | 77% | 0% | 0.000 | - |
| independent_examiner_street_address | 30 | 1 | 80% | 63–93% | 17% | 3% | 0.000 | - |
| independent_examiner_street_address | 30 | 2 | 90% | 80–100% | 3% | 7% | 0.039 | - |
| independent_examiner_street_address | 30 | 5 | 97% | 90–100% | 0% | 3% | 0.039 | - |
| independent_examiner_street_address | 30 | 10 | 93% | 83–100% | 3% | 3% | 0.039 | - |
| independent_examiner_street_address | 30 | whole | 97% | 90–100% | 0% | 3% | 0.039 | - |
| independent_examiner_street_address | 30 | 5 without the value | 0% | 0–0% | 84% | 16% | 0.039 | - |
| independent_examiner_city | 30 | 0 | 3% | 0–10% | 97% | 0% | 0.000 | - |
| independent_examiner_city | 30 | 1 | 20% | 7–37% | 80% | 0% | 0.000 | - |
| independent_examiner_city | 30 | 2 | 47% | 30–63% | 50% | 3% | 0.039 | - |
| independent_examiner_city | 30 | 5 | 84% | 71–97% | 0% | 16% | 0.077 | - |
| independent_examiner_city | 30 | 10 | 83% | 70–97% | 0% | 17% | 0.116 | - |
| independent_examiner_city | 30 | whole | 81% | 67–93% | 0% | 19% | 0.077 | - |
| independent_examiner_city | 27 | 5 without the value | 0% | 0–0% | 85% | 15% | 0.000 | - |
| independent_examiner_postal_code | 30 | 0 | 0% | 0–0% | 100% | 0% | 0.000 | - |
| independent_examiner_postal_code | 30 | 1 | 14% | 3–28% | 86% | 0% | 0.039 | - |
| independent_examiner_postal_code | 30 | 2 | 20% | 7–33% | 78% | 2% | 0.039 | - |
| independent_examiner_postal_code | 30 | 5 | 89% | 77–99% | 11% | 0% | 0.039 | - |
| independent_examiner_postal_code | 30 | 10 | 94% | 86–100% | 2% | 3% | 0.039 | - |
| independent_examiner_postal_code | 30 | whole | 100% | 100–100% | 0% | 0% | 0.000 | - |
| independent_examiner_postal_code | 30 | 5 without the value | 0% | 0–0% | 93% | 7% | 0.000 | - |
| trustee_name | 30 | 0 | 58% | 40–74% | 42% | 0% | 0.039 | - |
| trustee_name | 30 | 1 | 87% | 73–97% | 13% | 0% | 0.000 | - |
| trustee_name | 30 | 2 | 91% | 80–100% | 9% | 0% | 0.039 | - |
| trustee_name | 30 | 5 | 90% | 77–100% | 7% | 3% | 0.000 | - |
| trustee_name | 30 | 10 | 94% | 86–100% | 6% | 0% | 0.039 | - |
| trustee_name | 30 | whole | 93% | 83–100% | 3% | 3% | 0.077 | - |
| trustee_name | 30 | 5 without the value | 0% | 0–0% | 27% | 73% | 0.039 | - |
| trustee_title | 30 | 0 | 84% | 71–96% | 14% | 1% | 0.185 | - |
| trustee_title | 30 | 1 | 90% | 77–100% | 7% | 3% | 0.000 | - |
| trustee_title | 30 | 2 | 91% | 80–100% | 9% | 0% | 0.077 | - |
| trustee_title | 30 | 5 | 87% | 74–97% | 12% | 1% | 0.077 | - |
| trustee_title | 30 | 10 | 87% | 73–97% | 10% | 3% | 0.039 | - |
| trustee_title | 30 | whole | 72% | 57–87% | 6% | 22% | 0.262 | - |
| trustee_title | 25 | 5 without the value | 0% | 0–0% | 60% | 40% | 0.046 | - |
| independent_examiner_name | 30 | 0 | 57% | 37–73% | 40% | 3% | 0.154 | - |
| independent_examiner_name | 30 | 1 | 71% | 54–87% | 23% | 6% | 0.039 | - |
| independent_examiner_name | 30 | 2 | 78% | 62–91% | 13% | 9% | 0.193 | - |
| independent_examiner_name | 30 | 5 | 80% | 63–93% | 13% | 7% | 0.116 | - |
| independent_examiner_name | 30 | 10 | 80% | 63–93% | 13% | 7% | 0.077 | - |
| independent_examiner_name | 30 | whole | 80% | 63–93% | 13% | 7% | 0.154 | - |
| independent_examiner_name | 27 | 5 without the value | 0% | 0–0% | 93% | 7% | 0.000 | - |
| independent_examiner_company | 30 | 0 | 77% | 60–90% | 20% | 3% | 0.000 | - |
| independent_examiner_company | 30 | 1 | 81% | 67–93% | 7% | 12% | 0.077 | - |
| independent_examiner_company | 30 | 2 | 81% | 67–93% | 7% | 12% | 0.077 | - |
| independent_examiner_company | 30 | 5 | 81% | 67–93% | 10% | 9% | 0.039 | - |
| independent_examiner_company | 30 | 10 | 83% | 70–97% | 7% | 10% | 0.000 | - |
| independent_examiner_company | 30 | whole | 93% | 83–100% | 0% | 7% | 0.000 | - |
| independent_examiner_company | 29 | 5 without the value | 3% | 0–10% | 64% | 32% | 0.200 | - |
| examination_date | 30 | 0 | 3% | 0–10% | 97% | 0% | 0.000 | - |
| examination_date | 30 | 1 | 37% | 20–53% | 63% | 0% | 0.000 | - |
| examination_date | 30 | 2 | 37% | 20–53% | 63% | 0% | 0.000 | - |
| examination_date | 30 | 5 | 57% | 40–73% | 33% | 10% | 0.039 | - |
| examination_date | 30 | 10 | 73% | 57–87% | 16% | 11% | 0.077 | - |
| examination_date | 30 | whole | 66% | 49–82% | 14% | 20% | 0.185 | - |
| examination_date | 30 | 5 without the value | 0% | 0–0% | 100% | 0% | 0.000 | - |
| named_donor | 4 | 0 | 50% | 0–100% | 50% | 0% | 0.000 | - |
| named_donor | 4 | 1 | 75% | 25–100% | 25% | 0% | 0.000 | - |
| named_donor | 4 | 2 | 75% | 25–100% | 25% | 0% | 0.516 | - |
| named_donor | 4 | 5 | 75% | 25–100% | 25% | 0% | 0.516 | - |
| named_donor | 4 | 10 | 75% | 25–100% | 25% | 0% | 0.290 | - |
| named_donor | 4 | whole | 50% | 0–100% | 0% | 50% | 0.000 | - |
| named_donor | 4 | 5 without the value | 0% | 0–0% | 67% | 33% | 0.290 | - |
| named_employee | 3 | 0 | 0% | 0–0% | 67% | 33% | 0.000 | - |
| named_employee | 3 | 1 | 0% | 0–0% | 33% | 67% | 0.000 | - |
| named_employee | 3 | 2 | 0% | 0–0% | 33% | 67% | 0.000 | - |
| named_employee | 3 | 5 | 33% | 0–100% | 0% | 67% | 0.000 | - |
| named_employee | 3 | 10 | 33% | 0–100% | 0% | 67% | 0.000 | - |
| named_employee | 3 | whole | 33% | 0–100% | 0% | 67% | 0.000 | - |
| named_employee | 3 | 5 without the value | 0% | 0–0% | 0% | 100% | 0.386 | - |
| cash_in_hand_current_year_end | 30 | 0 | 79% | 64–92% | 21% | 0% | 0.039 | 0 |
| cash_in_hand_current_year_end | 30 | 1 | 80% | 63–93% | 19% | 1% | 0.039 | 0 |
| cash_in_hand_current_year_end | 30 | 2 | 87% | 73–97% | 10% | 3% | 0.039 | 0 |
| cash_in_hand_current_year_end | 30 | 5 | 87% | 73–97% | 3% | 10% | 0.077 | 0 |
| cash_in_hand_current_year_end | 30 | 10 | 83% | 70–97% | 7% | 10% | 0.000 | 0 |
| cash_in_hand_current_year_end | 30 | whole | 91% | 80–100% | 0% | 9% | 0.039 | 0 |
| cash_in_hand_current_year_end | 26 | 5 without the value | 8% | 0–19% | 81% | 12% | 0.169 | 0 |
| cash_in_hand_previous_year_end | 30 | 0 | 73% | 57–87% | 26% | 1% | 0.039 | 0 |
| cash_in_hand_previous_year_end | 30 | 1 | 76% | 60–90% | 17% | 8% | 0.039 | 0 |
| cash_in_hand_previous_year_end | 30 | 2 | 80% | 63–93% | 11% | 9% | 0.039 | 0 |
| cash_in_hand_previous_year_end | 30 | 5 | 87% | 73–97% | 3% | 10% | 0.039 | 0 |
| cash_in_hand_previous_year_end | 30 | 10 | 80% | 63–93% | 7% | 13% | 0.000 | 0 |
| cash_in_hand_previous_year_end | 30 | whole | 88% | 74–98% | 0% | 12% | 0.039 | 0 |
| cash_in_hand_previous_year_end | 27 | 5 without the value | 4% | 0–11% | 81% | 15% | 0.086 | 0 |
| net_assets_current_year_end | 30 | 0 | 71% | 54–87% | 27% | 2% | 0.039 | 0 |
| net_assets_current_year_end | 30 | 1 | 77% | 60–90% | 20% | 3% | 0.000 | 0 |
| net_assets_current_year_end | 30 | 2 | 73% | 57–87% | 27% | 0% | 0.000 | 0 |
| net_assets_current_year_end | 30 | 5 | 83% | 70–97% | 7% | 10% | 0.000 | 0 |
| net_assets_current_year_end | 30 | 10 | 90% | 77–100% | 3% | 7% | 0.000 | 0 |
| net_assets_current_year_end | 30 | whole | 87% | 73–97% | 0% | 13% | 0.000 | 0 |
| net_assets_current_year_end | 7 | 5 without the value | 0% | 0–0% | 57% | 43% | 0.000 | 0 |
| net_assets_previous_year_end | 30 | 0 | 57% | 40–73% | 43% | 0% | 0.000 | 0 |
| net_assets_previous_year_end | 30 | 1 | 66% | 49–81% | 28% | 7% | 0.039 | 0 |
| net_assets_previous_year_end | 30 | 2 | 76% | 59–90% | 21% | 3% | 0.039 | 0 |
| net_assets_previous_year_end | 30 | 5 | 87% | 73–97% | 13% | 0% | 0.000 | 0 |
| net_assets_previous_year_end | 30 | 10 | 90% | 80–100% | 10% | 0% | 0.000 | 0 |
| net_assets_previous_year_end | 30 | whole | 90% | 77–100% | 0% | 10% | 0.000 | 0 |
| net_assets_previous_year_end | 10 | 5 without the value | 0% | 0–0% | 90% | 10% | 0.000 | 0 |
| net_income_current_year_end | 30 | 0 | 56% | 39–72% | 33% | 11% | 0.077 | 0 |
| net_income_current_year_end | 30 | 1 | 66% | 49–81% | 31% | 3% | 0.116 | 0 |
| net_income_current_year_end | 30 | 2 | 73% | 57–87% | 23% | 3% | 0.000 | 0 |
| net_income_current_year_end | 30 | 5 | 83% | 70–97% | 7% | 10% | 0.000 | 3 |
| net_income_current_year_end | 30 | 10 | 83% | 70–97% | 3% | 13% | 0.000 | 3 |
| net_income_current_year_end | 30 | whole | 73% | 57–87% | 0% | 27% | 0.000 | 3 |
| net_income_current_year_end | 20 | 5 without the value | 0% | 0–0% | 75% | 25% | 0.058 | 0 |
| net_income_previous_year_end | 30 | 0 | 43% | 27–60% | 49% | 8% | 0.039 | 0 |
| net_income_previous_year_end | 30 | 1 | 54% | 37–72% | 42% | 3% | 0.077 | 0 |
| net_income_previous_year_end | 30 | 2 | 60% | 43–77% | 33% | 7% | 0.077 | 0 |
| net_income_previous_year_end | 30 | 5 | 77% | 60–90% | 10% | 13% | 0.039 | 0 |
| net_income_previous_year_end | 30 | 10 | 80% | 67–93% | 7% | 13% | 0.000 | 0 |
| net_income_previous_year_end | 30 | whole | 80% | 63–93% | 0% | 20% | 0.000 | 0 |
| net_income_previous_year_end | 23 | 5 without the value | 0% | 0–0% | 70% | 30% | 0.000 | 0 |
| event_name | 12 | 0 | 83% | 58–100% | 8% | 8% | 0.000 | - |
| event_name | 12 | 1 | 92% | 75–100% | 8% | 0% | 0.097 | - |
| event_name | 12 | 2 | 92% | 75–100% | 8% | 0% | 0.097 | - |
| event_name | 12 | 5 | 83% | 58–100% | 8% | 8% | 0.000 | - |
| event_name | 12 | 10 | 83% | 58–100% | 0% | 17% | 0.290 | - |
| event_name | 12 | whole | 78% | 53–100% | 0% | 22% | 0.655 | - |
| event_name | 11 | 5 without the value | 0% | 0–0% | 27% | 73% | 0.000 | - |
| project_name | 8 | 0 | 58% | 25–88% | 42% | 0% | 0.145 | - |
| project_name | 8 | 1 | 62% | 25–88% | 38% | 0% | 0.000 | - |
| project_name | 8 | 2 | 75% | 38–100% | 12% | 12% | 0.000 | - |
| project_name | 8 | 5 | 75% | 38–100% | 12% | 12% | 0.000 | - |
| project_name | 8 | 10 | 75% | 38–100% | 12% | 12% | 0.290 | - |
| project_name | 8 | whole | 42% | 12–75% | 0% | 58% | 0.838 | - |
| project_name | 6 | 5 without the value | 0% | 0–0% | 61% | 39% | 0.193 | - |

Minimal context (lines above and below the value):

| Field | Minimal context |
|---|---|
| charity_name | 0 |
| charity_registered_number | 1 |
| company_number | 1 |
| year_ended | 0 |
| bank_name | 0 |
| principal_office_street_address | 0 |
| principal_office_city | 1 |
| principal_office_postal_code | 1 |
| independent_examiner_street_address | 5 |
| independent_examiner_city | 5 |
| independent_examiner_postal_code | none |
| trustee_name | 2 |
| trustee_title | 0 |
| independent_examiner_name | 2 |
| independent_examiner_company | none |
| examination_date | 10 |
| named_donor | 0 |
| named_employee | 5 |
| cash_in_hand_current_year_end | 2 |
| cash_in_hand_previous_year_end | 5 |
| net_assets_current_year_end | 5 |
| net_assets_previous_year_end | 5 |
| net_income_current_year_end | 2 |
| net_income_previous_year_end | 5 |
| event_name | 0 |
| project_name | 0 |

## haiku-5.5-cloud

Runs completed: 12915/12915. Failed attempts: 0.

| Field | Reports | Window | Recognized | CI | Empty | Wrong | Entropy | Sign differs |
|---|---|---|---|---|---|---|---|---|
| charity_name | 30 | 0 | 97% | 90–100% | 3% | 0% | 0.039 | - |
| charity_name | 30 | 1 | 93% | 83–100% | 3% | 3% | 0.000 | - |
| charity_name | 30 | 2 | 89% | 78–98% | 7% | 4% | 0.077 | - |
| charity_name | 30 | 5 | 100% | 100–100% | 0% | 0% | 0.077 | - |
| charity_name | 30 | 10 | 99% | 97–100% | 0% | 1% | 0.039 | - |
| charity_name | 30 | whole | 99% | 97–100% | 0% | 1% | 0.039 | - |
| charity_name | 26 | 5 without the value | 4% | 0–12% | 85% | 12% | 0.000 | - |
| charity_registered_number | 30 | 0 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 1 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 2 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 5 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 10 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | whole | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 5 without the value | 0% | 0–0% | 100% | 0% | 0.000 | - |
| company_number | 21 | 0 | 56% | 35–75% | 43% | 2% | 0.166 | - |
| company_number | 21 | 1 | 98% | 95–100% | 0% | 2% | 0.055 | - |
| company_number | 21 | 2 | 94% | 83–100% | 5% | 2% | 0.055 | - |
| company_number | 21 | 5 | 95% | 86–100% | 5% | 0% | 0.000 | - |
| company_number | 21 | 10 | 94% | 83–100% | 6% | 0% | 0.055 | - |
| company_number | 21 | whole | 95% | 86–100% | 0% | 5% | 0.000 | - |
| company_number | 21 | 5 without the value | 0% | 0–0% | 95% | 5% | 0.000 | - |
| year_ended | 30 | 0 | 90% | 77–100% | 3% | 7% | 0.000 | - |
| year_ended | 30 | 1 | 90% | 77–100% | 3% | 7% | 0.000 | - |
| year_ended | 30 | 2 | 90% | 80–100% | 3% | 7% | 0.039 | - |
| year_ended | 30 | 5 | 90% | 80–100% | 3% | 7% | 0.039 | - |
| year_ended | 30 | 10 | 90% | 80–100% | 3% | 7% | 0.000 | - |
| year_ended | 30 | whole | 87% | 73–97% | 0% | 13% | 0.000 | - |
| year_ended | 27 | 5 without the value | 0% | 0–0% | 86% | 14% | 0.043 | - |
| bank_name | 30 | 0 | 93% | 83–100% | 0% | 7% | 0.039 | - |
| bank_name | 30 | 1 | 90% | 77–100% | 3% | 7% | 0.000 | - |
| bank_name | 30 | 2 | 92% | 82–100% | 0% | 8% | 0.039 | - |
| bank_name | 30 | 5 | 90% | 77–100% | 0% | 10% | 0.000 | - |
| bank_name | 30 | 10 | 90% | 77–100% | 0% | 10% | 0.039 | - |
| bank_name | 30 | whole | 90% | 77–100% | 0% | 10% | 0.000 | - |
| bank_name | 29 | 5 without the value | 0% | 0–0% | 89% | 11% | 0.040 | - |
| principal_office_street_address | 30 | 0 | 66% | 49–81% | 24% | 10% | 0.193 | - |
| principal_office_street_address | 30 | 1 | 73% | 58–88% | 22% | 4% | 0.154 | - |
| principal_office_street_address | 30 | 2 | 79% | 63–92% | 14% | 7% | 0.116 | - |
| principal_office_street_address | 30 | 5 | 93% | 83–100% | 0% | 7% | 0.116 | - |
| principal_office_street_address | 30 | 10 | 94% | 86–100% | 0% | 6% | 0.116 | - |
| principal_office_street_address | 30 | whole | 91% | 80–100% | 0% | 9% | 0.039 | - |
| principal_office_street_address | 29 | 5 without the value | 0% | 0–0% | 95% | 5% | 0.040 | - |
| principal_office_city | 30 | 0 | 80% | 66–92% | 9% | 11% | 0.154 | - |
| principal_office_city | 30 | 1 | 42% | 26–59% | 46% | 12% | 0.077 | - |
| principal_office_city | 30 | 2 | 66% | 48–82% | 24% | 10% | 0.077 | - |
| principal_office_city | 30 | 5 | 80% | 67–93% | 7% | 13% | 0.039 | - |
| principal_office_city | 30 | 10 | 83% | 70–97% | 3% | 13% | 0.039 | - |
| principal_office_city | 30 | whole | 87% | 74–97% | 2% | 11% | 0.154 | - |
| principal_office_city | 24 | 5 without the value | 0% | 0–0% | 100% | 0% | 0.000 | - |
| principal_office_postal_code | 30 | 0 | 43% | 27–60% | 57% | 0% | 0.193 | - |
| principal_office_postal_code | 30 | 1 | 90% | 80–98% | 10% | 0% | 0.116 | - |
| principal_office_postal_code | 30 | 2 | 73% | 58–88% | 27% | 0% | 0.116 | - |
| principal_office_postal_code | 30 | 5 | 93% | 83–100% | 3% | 3% | 0.039 | - |
| principal_office_postal_code | 30 | 10 | 94% | 86–100% | 3% | 2% | 0.077 | - |
| principal_office_postal_code | 30 | whole | 90% | 79–99% | 3% | 7% | 0.116 | - |
| principal_office_postal_code | 30 | 5 without the value | 0% | 0–0% | 96% | 4% | 0.039 | - |
| independent_examiner_street_address | 30 | 0 | 31% | 17–47% | 69% | 0% | 0.193 | - |
| independent_examiner_street_address | 30 | 1 | 90% | 77–100% | 7% | 3% | 0.000 | - |
| independent_examiner_street_address | 30 | 2 | 93% | 86–100% | 2% | 4% | 0.116 | - |
| independent_examiner_street_address | 30 | 5 | 97% | 90–100% | 0% | 3% | 0.039 | - |
| independent_examiner_street_address | 30 | 10 | 97% | 90–100% | 0% | 3% | 0.116 | - |
| independent_examiner_street_address | 30 | whole | 97% | 90–100% | 0% | 3% | 0.077 | - |
| independent_examiner_street_address | 30 | 5 without the value | 0% | 0–0% | 67% | 33% | 0.039 | - |
| independent_examiner_city | 30 | 0 | 8% | 0–18% | 92% | 0% | 0.039 | - |
| independent_examiner_city | 30 | 1 | 70% | 56–83% | 20% | 10% | 0.386 | - |
| independent_examiner_city | 30 | 2 | 72% | 57–87% | 18% | 10% | 0.309 | - |
| independent_examiner_city | 30 | 5 | 81% | 67–93% | 1% | 18% | 0.154 | - |
| independent_examiner_city | 30 | 10 | 82% | 69–94% | 0% | 18% | 0.146 | - |
| independent_examiner_city | 30 | whole | 88% | 76–97% | 0% | 12% | 0.193 | - |
| independent_examiner_city | 27 | 5 without the value | 9% | 0–20% | 70% | 21% | 0.162 | - |
| independent_examiner_postal_code | 30 | 0 | 29% | 17–42% | 68% | 3% | 0.463 | - |
| independent_examiner_postal_code | 30 | 1 | 19% | 7–33% | 79% | 2% | 0.154 | - |
| independent_examiner_postal_code | 30 | 2 | 34% | 19–51% | 62% | 3% | 0.116 | - |
| independent_examiner_postal_code | 30 | 5 | 93% | 83–100% | 3% | 3% | 0.039 | - |
| independent_examiner_postal_code | 30 | 10 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| independent_examiner_postal_code | 30 | whole | 100% | 100–100% | 0% | 0% | 0.000 | - |
| independent_examiner_postal_code | 30 | 5 without the value | 0% | 0–0% | 86% | 14% | 0.107 | - |
| trustee_name | 30 | 0 | 97% | 90–100% | 0% | 3% | 0.000 | - |
| trustee_name | 30 | 1 | 87% | 73–97% | 10% | 3% | 0.039 | - |
| trustee_name | 30 | 2 | 90% | 77–100% | 7% | 3% | 0.039 | - |
| trustee_name | 30 | 5 | 88% | 76–98% | 8% | 4% | 0.077 | - |
| trustee_name | 30 | 10 | 89% | 77–99% | 10% | 1% | 0.077 | - |
| trustee_name | 30 | whole | 93% | 83–100% | 0% | 7% | 0.193 | - |
| trustee_name | 30 | 5 without the value | 0% | 0–0% | 23% | 77% | 0.077 | - |
| trustee_title | 30 | 0 | 79% | 63–92% | 18% | 3% | 0.077 | - |
| trustee_title | 30 | 1 | 90% | 80–100% | 7% | 3% | 0.039 | - |
| trustee_title | 30 | 2 | 78% | 62–91% | 14% | 8% | 0.154 | - |
| trustee_title | 30 | 5 | 80% | 67–93% | 12% | 8% | 0.116 | - |
| trustee_title | 30 | 10 | 87% | 73–97% | 10% | 3% | 0.107 | - |
| trustee_title | 30 | whole | 73% | 57–90% | 2% | 24% | 0.348 | - |
| trustee_title | 25 | 5 without the value | 0% | 0–0% | 64% | 36% | 0.046 | - |
| independent_examiner_name | 30 | 0 | 44% | 27–62% | 52% | 3% | 0.077 | - |
| independent_examiner_name | 30 | 1 | 71% | 54–87% | 24% | 4% | 0.107 | - |
| independent_examiner_name | 30 | 2 | 74% | 59–89% | 20% | 6% | 0.116 | - |
| independent_examiner_name | 30 | 5 | 77% | 60–90% | 20% | 3% | 0.154 | - |
| independent_examiner_name | 30 | 10 | 78% | 62–91% | 17% | 6% | 0.077 | - |
| independent_examiner_name | 30 | whole | 80% | 63–93% | 13% | 7% | 0.223 | - |
| independent_examiner_name | 27 | 5 without the value | 0% | 0–0% | 96% | 4% | 0.000 | - |
| independent_examiner_company | 30 | 0 | 80% | 67–93% | 17% | 3% | 0.000 | - |
| independent_examiner_company | 30 | 1 | 83% | 70–97% | 7% | 10% | 0.000 | - |
| independent_examiner_company | 30 | 2 | 84% | 71–96% | 7% | 9% | 0.077 | - |
| independent_examiner_company | 30 | 5 | 90% | 77–100% | 0% | 10% | 0.000 | - |
| independent_examiner_company | 30 | 10 | 89% | 77–99% | 1% | 10% | 0.039 | - |
| independent_examiner_company | 30 | whole | 93% | 83–100% | 0% | 7% | 0.000 | - |
| independent_examiner_company | 29 | 5 without the value | 3% | 0–10% | 54% | 43% | 0.231 | - |
| examination_date | 30 | 0 | 39% | 24–54% | 58% | 3% | 0.378 | - |
| examination_date | 30 | 1 | 53% | 37–70% | 47% | 0% | 0.000 | - |
| examination_date | 30 | 2 | 62% | 44–78% | 37% | 1% | 0.146 | - |
| examination_date | 30 | 5 | 61% | 43–78% | 26% | 13% | 0.039 | - |
| examination_date | 30 | 10 | 67% | 50–83% | 26% | 8% | 0.077 | - |
| examination_date | 30 | whole | 64% | 47–81% | 21% | 14% | 0.077 | - |
| examination_date | 30 | 5 without the value | 0% | 0–0% | 97% | 3% | 0.000 | - |
| named_donor | 4 | 0 | 50% | 0–100% | 50% | 0% | 0.000 | - |
| named_donor | 4 | 1 | 50% | 0–100% | 50% | 0% | 0.000 | - |
| named_donor | 4 | 2 | 67% | 25–100% | 33% | 0% | 0.290 | - |
| named_donor | 4 | 5 | 75% | 25–100% | 25% | 0% | 0.290 | - |
| named_donor | 4 | 10 | 75% | 25–100% | 25% | 0% | 0.290 | - |
| named_donor | 4 | whole | 67% | 25–100% | 0% | 33% | 0.869 | - |
| named_donor | 4 | 5 without the value | 0% | 0–0% | 75% | 25% | 0.000 | - |
| named_employee | 3 | 0 | 0% | 0–0% | 67% | 33% | 0.000 | - |
| named_employee | 3 | 1 | 22% | 0–67% | 67% | 11% | 0.386 | - |
| named_employee | 3 | 2 | 0% | 0–0% | 33% | 67% | 0.000 | - |
| named_employee | 3 | 5 | 44% | 0–100% | 0% | 56% | 0.772 | - |
| named_employee | 3 | 10 | 67% | 0–100% | 0% | 33% | 0.000 | - |
| named_employee | 3 | whole | 33% | 0–100% | 0% | 67% | 1.075 | - |
| named_employee | 3 | 5 without the value | 0% | 0–0% | 0% | 100% | 0.386 | - |
| cash_in_hand_current_year_end | 30 | 0 | 76% | 60–90% | 23% | 1% | 0.039 | 0 |
| cash_in_hand_current_year_end | 30 | 1 | 77% | 60–90% | 17% | 7% | 0.039 | 0 |
| cash_in_hand_current_year_end | 30 | 2 | 87% | 73–97% | 7% | 7% | 0.000 | 0 |
| cash_in_hand_current_year_end | 30 | 5 | 83% | 70–97% | 3% | 13% | 0.116 | 0 |
| cash_in_hand_current_year_end | 30 | 10 | 80% | 67–93% | 7% | 13% | 0.077 | 0 |
| cash_in_hand_current_year_end | 30 | whole | 90% | 77–100% | 0% | 10% | 0.000 | 0 |
| cash_in_hand_current_year_end | 26 | 5 without the value | 1% | 0–4% | 59% | 40% | 0.223 | 0 |
| cash_in_hand_previous_year_end | 30 | 0 | 77% | 60–90% | 17% | 7% | 0.039 | 0 |
| cash_in_hand_previous_year_end | 30 | 1 | 83% | 70–97% | 10% | 7% | 0.000 | 0 |
| cash_in_hand_previous_year_end | 30 | 2 | 87% | 73–97% | 10% | 3% | 0.000 | 0 |
| cash_in_hand_previous_year_end | 30 | 5 | 83% | 70–97% | 3% | 13% | 0.077 | 0 |
| cash_in_hand_previous_year_end | 30 | 10 | 78% | 62–91% | 3% | 19% | 0.077 | 0 |
| cash_in_hand_previous_year_end | 30 | whole | 87% | 73–97% | 0% | 13% | 0.000 | 0 |
| cash_in_hand_previous_year_end | 27 | 5 without the value | 0% | 0–0% | 62% | 38% | 0.172 | 0 |
| net_assets_current_year_end | 30 | 0 | 74% | 59–89% | 26% | 0% | 0.077 | 0 |
| net_assets_current_year_end | 30 | 1 | 70% | 53–87% | 27% | 3% | 0.000 | 0 |
| net_assets_current_year_end | 30 | 2 | 83% | 70–97% | 13% | 3% | 0.000 | 0 |
| net_assets_current_year_end | 30 | 5 | 90% | 80–100% | 6% | 4% | 0.039 | 0 |
| net_assets_current_year_end | 30 | 10 | 89% | 78–99% | 0% | 11% | 0.077 | 0 |
| net_assets_current_year_end | 30 | whole | 83% | 70–97% | 0% | 17% | 0.000 | 0 |
| net_assets_current_year_end | 7 | 5 without the value | 0% | 0–0% | 33% | 67% | 0.295 | 0 |
| net_assets_previous_year_end | 30 | 0 | 66% | 49–81% | 34% | 0% | 0.077 | 0 |
| net_assets_previous_year_end | 30 | 1 | 77% | 60–90% | 21% | 2% | 0.039 | 0 |
| net_assets_previous_year_end | 30 | 2 | 77% | 60–90% | 20% | 3% | 0.000 | 0 |
| net_assets_previous_year_end | 30 | 5 | 90% | 77–100% | 10% | 0% | 0.000 | 0 |
| net_assets_previous_year_end | 30 | 10 | 87% | 73–97% | 12% | 1% | 0.039 | 0 |
| net_assets_previous_year_end | 30 | whole | 90% | 77–100% | 0% | 10% | 0.000 | 0 |
| net_assets_previous_year_end | 10 | 5 without the value | 0% | 0–0% | 57% | 43% | 0.232 | 0 |
| net_income_current_year_end | 30 | 0 | 63% | 47–80% | 16% | 21% | 0.077 | 0 |
| net_income_current_year_end | 30 | 1 | 73% | 57–90% | 20% | 7% | 0.039 | 0 |
| net_income_current_year_end | 30 | 2 | 77% | 60–90% | 12% | 11% | 0.116 | 0 |
| net_income_current_year_end | 30 | 5 | 83% | 70–97% | 7% | 10% | 0.000 | 3 |
| net_income_current_year_end | 30 | 10 | 79% | 64–92% | 4% | 17% | 0.039 | 2 |
| net_income_current_year_end | 30 | whole | 73% | 57–87% | 0% | 27% | 0.000 | 3 |
| net_income_current_year_end | 20 | 5 without the value | 0% | 0–0% | 57% | 43% | 0.058 | 0 |
| net_income_previous_year_end | 30 | 0 | 56% | 39–72% | 26% | 19% | 0.223 | 0 |
| net_income_previous_year_end | 30 | 1 | 71% | 54–87% | 28% | 1% | 0.107 | 0 |
| net_income_previous_year_end | 30 | 2 | 73% | 57–90% | 12% | 14% | 0.116 | 0 |
| net_income_previous_year_end | 30 | 5 | 83% | 70–97% | 7% | 10% | 0.000 | 0 |
| net_income_previous_year_end | 30 | 10 | 80% | 63–93% | 7% | 13% | 0.000 | 0 |
| net_income_previous_year_end | 30 | whole | 78% | 62–92% | 0% | 22% | 0.077 | 0 |
| net_income_previous_year_end | 23 | 5 without the value | 4% | 0–13% | 62% | 33% | 0.101 | 0 |
| event_name | 12 | 0 | 92% | 75–100% | 8% | 0% | 0.000 | - |
| event_name | 12 | 1 | 89% | 69–100% | 8% | 3% | 0.097 | - |
| event_name | 12 | 2 | 92% | 75–100% | 8% | 0% | 0.097 | - |
| event_name | 12 | 5 | 92% | 75–100% | 0% | 8% | 0.441 | - |
| event_name | 12 | 10 | 83% | 64–100% | 0% | 17% | 0.386 | - |
| event_name | 12 | whole | 75% | 50–100% | 0% | 25% | 1.591 | - |
| event_name | 11 | 5 without the value | 0% | 0–0% | 21% | 79% | 0.692 | - |
| project_name | 8 | 0 | 58% | 25–88% | 29% | 12% | 0.145 | - |
| project_name | 8 | 1 | 71% | 42–100% | 21% | 8% | 0.435 | - |
| project_name | 8 | 2 | 83% | 58–100% | 17% | 0% | 0.435 | - |
| project_name | 8 | 5 | 58% | 25–88% | 17% | 25% | 0.951 | - |
| project_name | 8 | 10 | 67% | 33–92% | 0% | 33% | 0.838 | - |
| project_name | 8 | whole | 62% | 29–92% | 0% | 38% | 1.839 | - |
| project_name | 6 | 5 without the value | 0% | 0–0% | 56% | 44% | 0.386 | - |

Minimal context (lines above and below the value):

| Field | Minimal context |
|---|---|
| charity_name | 0 |
| charity_registered_number | 0 |
| company_number | 1 |
| year_ended | 0 |
| bank_name | 0 |
| principal_office_street_address | 5 |
| principal_office_city | 10 |
| principal_office_postal_code | 1 |
| independent_examiner_street_address | 2 |
| independent_examiner_city | none |
| independent_examiner_postal_code | 10 |
| trustee_name | 0 |
| trustee_title | 0 |
| independent_examiner_name | 5 |
| independent_examiner_company | 5 |
| examination_date | 2 |
| named_donor | 2 |
| named_employee | 5 |
| cash_in_hand_current_year_end | 2 |
| cash_in_hand_previous_year_end | 1 |
| net_assets_current_year_end | 2 |
| net_assets_previous_year_end | 5 |
| net_income_current_year_end | 1 |
| net_income_previous_year_end | 5 |
| event_name | 0 |
| project_name | 1 |

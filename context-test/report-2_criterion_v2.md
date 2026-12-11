# Context test

a-graph: a-graph 0.14.0. Criterion of recognition: version 2 (recognition.py). Protocol: PROTOCOL.md. Seed 20261128; up to 30 reports per field; windows 0, 1, 2, 5, 10 lines and the whole report; 3 repetitions.

Recognized, empty, wrong: share of the answers, mean over the reports of the field. CI: 95% bootstrap over the reports. Entropy: mean over the reports of the entropy of the answers of the repetitions (bits, Miller-Madow, values normalized as in the benchmark). Minimal context: the smallest window whose rate of recognition reaches 95% of the rate with the whole report; none when no window reaches it; undefined when the whole report gives 0. The rows "without the value" are the negative control: the window of 5 lines without the lines of the value, on the reports where the value is on no other line of it; there an answer should not be recognized.

## gpt-oss-20b-cloud

Runs completed: 12915/12915. Failed attempts: 43.

| Field | Reports | Window | Recognized | CI | Empty | Wrong | Entropy | Sign differs |
|---|---|---|---|---|---|---|---|---|
| charity_name | 30 | 0 | 83% | 71–93% | 13% | 3% | 0.292 | - |
| charity_name | 30 | 1 | 64% | 50–79% | 34% | 1% | 0.378 | - |
| charity_name | 30 | 2 | 80% | 67–92% | 13% | 7% | 0.223 | - |
| charity_name | 30 | 5 | 80% | 67–91% | 14% | 6% | 0.270 | - |
| charity_name | 30 | 10 | 78% | 66–89% | 19% | 3% | 0.378 | - |
| charity_name | 30 | whole | 100% | 100–100% | 0% | 0% | 0.039 | - |
| charity_name | 26 | 5 without the value | 4% | 0–12% | 85% | 12% | 0.045 | - |
| charity_registered_number | 30 | 0 | 99% | 97–100% | 1% | 0% | 0.039 | - |
| charity_registered_number | 30 | 1 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 2 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 5 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 10 | 99% | 97–100% | 0% | 1% | 0.039 | - |
| charity_registered_number | 30 | whole | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 5 without the value | 0% | 0–0% | 91% | 9% | 0.069 | - |
| company_number | 21 | 0 | 40% | 21–60% | 60% | 0% | 0.055 | - |
| company_number | 21 | 1 | 75% | 59–89% | 24% | 2% | 0.331 | - |
| company_number | 21 | 2 | 71% | 52–89% | 25% | 3% | 0.110 | - |
| company_number | 21 | 5 | 83% | 67–95% | 13% | 5% | 0.110 | - |
| company_number | 21 | 10 | 76% | 59–92% | 17% | 6% | 0.166 | - |
| company_number | 21 | whole | 90% | 76–100% | 0% | 10% | 0.000 | - |
| company_number | 21 | 5 without the value | 0% | 0–0% | 86% | 14% | 0.110 | - |
| year_ended | 30 | 0 | 61% | 49–73% | 32% | 7% | 0.678 | - |
| year_ended | 30 | 1 | 60% | 44–74% | 37% | 3% | 0.425 | - |
| year_ended | 30 | 2 | 79% | 66–91% | 19% | 2% | 0.232 | - |
| year_ended | 30 | 5 | 76% | 62–88% | 20% | 4% | 0.270 | - |
| year_ended | 30 | 10 | 84% | 72–94% | 9% | 7% | 0.223 | - |
| year_ended | 30 | whole | 87% | 73–97% | 0% | 13% | 0.039 | - |
| year_ended | 27 | 5 without the value | 0% | 0–0% | 93% | 7% | 0.086 | - |
| bank_name | 30 | 0 | 79% | 66–91% | 7% | 14% | 0.193 | - |
| bank_name | 30 | 1 | 81% | 69–92% | 9% | 10% | 0.301 | - |
| bank_name | 30 | 2 | 79% | 66–90% | 9% | 12% | 0.309 | - |
| bank_name | 30 | 5 | 67% | 51–81% | 17% | 17% | 0.193 | - |
| bank_name | 30 | 10 | 66% | 52–79% | 17% | 18% | 0.416 | - |
| bank_name | 30 | whole | 78% | 62–91% | 0% | 22% | 0.116 | - |
| bank_name | 29 | 5 without the value | 0% | 0–0% | 75% | 25% | 0.360 | - |
| principal_office_street_address | 30 | 0 | 76% | 63–87% | 14% | 10% | 0.532 | - |
| principal_office_street_address | 30 | 1 | 89% | 78–98% | 3% | 8% | 0.270 | - |
| principal_office_street_address | 30 | 2 | 86% | 72–97% | 1% | 13% | 0.232 | - |
| principal_office_street_address | 30 | 5 | 87% | 73–97% | 0% | 13% | 0.154 | - |
| principal_office_street_address | 30 | 10 | 89% | 77–99% | 0% | 11% | 0.232 | - |
| principal_office_street_address | 30 | whole | 86% | 73–96% | 0% | 14% | 0.339 | - |
| principal_office_street_address | 29 | 5 without the value | 0% | 0–0% | 63% | 37% | 0.200 | - |
| principal_office_city | 30 | 0 | 66% | 51–79% | 21% | 13% | 0.463 | - |
| principal_office_city | 30 | 1 | 83% | 70–97% | 0% | 17% | 0.185 | - |
| principal_office_city | 30 | 2 | 83% | 70–97% | 0% | 17% | 0.232 | - |
| principal_office_city | 30 | 5 | 82% | 69–94% | 3% | 14% | 0.232 | - |
| principal_office_city | 30 | 10 | 80% | 63–93% | 0% | 20% | 0.232 | - |
| principal_office_city | 30 | whole | 83% | 70–97% | 1% | 16% | 0.232 | - |
| principal_office_city | 24 | 5 without the value | 14% | 4–26% | 69% | 17% | 0.435 | - |
| principal_office_postal_code | 30 | 0 | 72% | 60–84% | 24% | 3% | 0.463 | - |
| principal_office_postal_code | 30 | 1 | 98% | 94–100% | 1% | 1% | 0.077 | - |
| principal_office_postal_code | 30 | 2 | 94% | 88–100% | 0% | 6% | 0.146 | - |
| principal_office_postal_code | 30 | 5 | 93% | 84–100% | 3% | 3% | 0.077 | - |
| principal_office_postal_code | 30 | 10 | 99% | 97–100% | 0% | 1% | 0.077 | - |
| principal_office_postal_code | 30 | whole | 90% | 79–98% | 4% | 6% | 0.146 | - |
| principal_office_postal_code | 30 | 5 without the value | 0% | 0–0% | 86% | 14% | 0.154 | - |
| independent_examiner_street_address | 30 | 0 | 3% | 0–10% | 97% | 0% | 0.000 | - |
| independent_examiner_street_address | 30 | 1 | 30% | 16–46% | 57% | 13% | 0.447 | - |
| independent_examiner_street_address | 30 | 2 | 56% | 40–70% | 31% | 13% | 0.756 | - |
| independent_examiner_street_address | 30 | 5 | 76% | 61–88% | 13% | 11% | 0.455 | - |
| independent_examiner_street_address | 30 | 10 | 77% | 64–88% | 9% | 14% | 0.579 | - |
| independent_examiner_street_address | 30 | whole | 86% | 72–97% | 3% | 11% | 0.232 | - |
| independent_examiner_street_address | 30 | 5 without the value | 0% | 0–0% | 34% | 66% | 0.731 | - |
| independent_examiner_city | 30 | 0 | 2% | 0–7% | 98% | 0% | 0.039 | - |
| independent_examiner_city | 30 | 1 | 4% | 0–12% | 96% | 0% | 0.039 | - |
| independent_examiner_city | 30 | 2 | 21% | 9–34% | 78% | 1% | 0.154 | - |
| independent_examiner_city | 30 | 5 | 53% | 37–69% | 36% | 11% | 0.378 | - |
| independent_examiner_city | 30 | 10 | 57% | 41–73% | 28% | 16% | 0.309 | - |
| independent_examiner_city | 30 | whole | 73% | 58–88% | 6% | 21% | 0.146 | - |
| independent_examiner_city | 27 | 5 without the value | 4% | 0–9% | 63% | 33% | 0.692 | - |
| independent_examiner_postal_code | 30 | 0 | 0% | 0–0% | 99% | 1% | 0.039 | - |
| independent_examiner_postal_code | 30 | 1 | 4% | 0–12% | 93% | 2% | 0.077 | - |
| independent_examiner_postal_code | 30 | 2 | 6% | 0–14% | 92% | 2% | 0.077 | - |
| independent_examiner_postal_code | 30 | 5 | 57% | 43–70% | 34% | 9% | 0.610 | - |
| independent_examiner_postal_code | 30 | 10 | 82% | 72–91% | 13% | 4% | 0.455 | - |
| independent_examiner_postal_code | 30 | whole | 98% | 93–100% | 0% | 2% | 0.107 | - |
| independent_examiner_postal_code | 30 | 5 without the value | 0% | 0–0% | 89% | 11% | 0.193 | - |
| trustee_name | 30 | 0 | 97% | 91–100% | 3% | 0% | 0.116 | - |
| trustee_name | 30 | 1 | 87% | 76–96% | 11% | 2% | 0.254 | - |
| trustee_name | 30 | 2 | 89% | 78–97% | 10% | 1% | 0.348 | - |
| trustee_name | 30 | 5 | 78% | 64–90% | 16% | 7% | 0.348 | - |
| trustee_name | 30 | 10 | 81% | 68–93% | 18% | 1% | 0.270 | - |
| trustee_name | 30 | whole | 91% | 82–98% | 4% | 4% | 0.408 | - |
| trustee_name | 30 | 5 without the value | 0% | 0–0% | 28% | 72% | 0.507 | - |
| trustee_title | 30 | 0 | 58% | 43–72% | 41% | 1% | 0.463 | - |
| trustee_title | 30 | 1 | 77% | 62–89% | 20% | 3% | 0.301 | - |
| trustee_title | 30 | 2 | 76% | 60–89% | 19% | 6% | 0.369 | - |
| trustee_title | 30 | 5 | 72% | 56–87% | 21% | 7% | 0.223 | - |
| trustee_title | 30 | 10 | 70% | 53–84% | 24% | 6% | 0.361 | - |
| trustee_title | 30 | whole | 60% | 42–77% | 20% | 20% | 0.507 | - |
| trustee_title | 25 | 5 without the value | 0% | 0–0% | 64% | 36% | 0.222 | - |
| independent_examiner_name | 30 | 0 | 8% | 0–18% | 92% | 0% | 0.039 | - |
| independent_examiner_name | 30 | 1 | 44% | 29–60% | 54% | 1% | 0.416 | - |
| independent_examiner_name | 30 | 2 | 60% | 44–76% | 33% | 7% | 0.532 | - |
| independent_examiner_name | 30 | 5 | 71% | 58–84% | 23% | 6% | 0.494 | - |
| independent_examiner_name | 30 | 10 | 82% | 70–92% | 10% | 8% | 0.494 | - |
| independent_examiner_name | 30 | whole | 90% | 80–98% | 2% | 8% | 0.425 | - |
| independent_examiner_name | 27 | 5 without the value | 0% | 0–0% | 62% | 38% | 0.429 | - |
| independent_examiner_company | 30 | 0 | 14% | 8–22% | 82% | 3% | 0.524 | - |
| independent_examiner_company | 30 | 1 | 39% | 27–52% | 48% | 13% | 0.648 | - |
| independent_examiner_company | 30 | 2 | 49% | 34–63% | 40% | 11% | 0.601 | - |
| independent_examiner_company | 30 | 5 | 59% | 44–73% | 23% | 18% | 0.640 | - |
| independent_examiner_company | 30 | 10 | 53% | 37–70% | 30% | 17% | 0.400 | - |
| independent_examiner_company | 30 | whole | 74% | 60–87% | 3% | 22% | 0.301 | - |
| independent_examiner_company | 29 | 5 without the value | 2% | 0–7% | 69% | 29% | 0.462 | - |
| examination_date | 30 | 0 | 0% | 0–0% | 100% | 0% | 0.000 | - |
| examination_date | 30 | 1 | 19% | 8–32% | 81% | 0% | 0.154 | - |
| examination_date | 30 | 2 | 26% | 13–40% | 74% | 0% | 0.232 | - |
| examination_date | 30 | 5 | 48% | 31–64% | 49% | 3% | 0.262 | - |
| examination_date | 30 | 10 | 66% | 50–81% | 27% | 8% | 0.339 | - |
| examination_date | 30 | whole | 69% | 53–84% | 17% | 14% | 0.339 | - |
| examination_date | 30 | 5 without the value | 0% | 0–0% | 90% | 10% | 0.262 | - |
| named_donor | 4 | 0 | 42% | 0–83% | 58% | 0% | 0.516 | - |
| named_donor | 4 | 1 | 25% | 0–50% | 75% | 0% | 0.579 | - |
| named_donor | 4 | 2 | 50% | 0–100% | 50% | 0% | 0.290 | - |
| named_donor | 4 | 5 | 25% | 0–50% | 75% | 0% | 0.579 | - |
| named_donor | 4 | 10 | 25% | 0–75% | 75% | 0% | 0.290 | - |
| named_donor | 4 | whole | 67% | 25–100% | 0% | 33% | 1.096 | - |
| named_donor | 4 | 5 without the value | 0% | 0–0% | 100% | 0% | 0.000 | - |
| named_employee | 3 | 0 | 11% | 0–33% | 89% | 0% | 0.386 | - |
| named_employee | 3 | 1 | 0% | 0–0% | 56% | 44% | 1.075 | - |
| named_employee | 3 | 2 | 0% | 0–0% | 67% | 33% | 0.772 | - |
| named_employee | 3 | 5 | 0% | 0–0% | 44% | 56% | 0.772 | - |
| named_employee | 3 | 10 | 0% | 0–0% | 56% | 44% | 0.772 | - |
| named_employee | 3 | whole | 11% | 0–33% | 33% | 56% | 0.772 | - |
| named_employee | 3 | 5 without the value | 0% | 0–0% | 100% | 0% | 0.000 | - |
| cash_in_hand_current_year_end | 30 | 0 | 88% | 76–98% | 6% | 7% | 0.077 | 0 |
| cash_in_hand_current_year_end | 30 | 1 | 71% | 56–86% | 14% | 14% | 0.232 | 0 |
| cash_in_hand_current_year_end | 30 | 2 | 67% | 52–80% | 10% | 23% | 0.563 | 0 |
| cash_in_hand_current_year_end | 30 | 5 | 69% | 52–84% | 4% | 27% | 0.391 | 0 |
| cash_in_hand_current_year_end | 30 | 10 | 74% | 60–89% | 7% | 19% | 0.292 | 0 |
| cash_in_hand_current_year_end | 30 | whole | 84% | 72–96% | 0% | 16% | 0.185 | 0 |
| cash_in_hand_current_year_end | 26 | 5 without the value | 4% | 0–10% | 73% | 23% | 0.178 | 0 |
| cash_in_hand_previous_year_end | 30 | 0 | 74% | 60–87% | 12% | 13% | 0.309 | 0 |
| cash_in_hand_previous_year_end | 30 | 1 | 60% | 44–76% | 12% | 28% | 0.571 | 0 |
| cash_in_hand_previous_year_end | 30 | 2 | 63% | 49–77% | 14% | 22% | 0.593 | 0 |
| cash_in_hand_previous_year_end | 30 | 5 | 68% | 53–81% | 9% | 23% | 0.447 | 0 |
| cash_in_hand_previous_year_end | 30 | 10 | 80% | 66–93% | 4% | 16% | 0.193 | 0 |
| cash_in_hand_previous_year_end | 30 | whole | 79% | 66–91% | 0% | 21% | 0.322 | 0 |
| cash_in_hand_previous_year_end | 27 | 5 without the value | 0% | 0–0% | 84% | 16% | 0.086 | 0 |
| net_assets_current_year_end | 30 | 0 | 64% | 49–80% | 30% | 6% | 0.262 | 0 |
| net_assets_current_year_end | 30 | 1 | 67% | 52–80% | 19% | 14% | 0.425 | 0 |
| net_assets_current_year_end | 30 | 2 | 69% | 53–83% | 16% | 16% | 0.447 | 0 |
| net_assets_current_year_end | 30 | 5 | 76% | 61–88% | 11% | 13% | 0.270 | 0 |
| net_assets_current_year_end | 30 | 10 | 77% | 62–89% | 6% | 18% | 0.301 | 0 |
| net_assets_current_year_end | 30 | whole | 86% | 72–97% | 0% | 14% | 0.116 | 0 |
| net_assets_current_year_end | 7 | 5 without the value | 0% | 0–0% | 43% | 57% | 0.993 | 0 |
| net_assets_previous_year_end | 30 | 0 | 56% | 39–71% | 36% | 9% | 0.262 | 0 |
| net_assets_previous_year_end | 30 | 1 | 62% | 47–77% | 20% | 18% | 0.378 | 0 |
| net_assets_previous_year_end | 30 | 2 | 66% | 49–80% | 20% | 14% | 0.361 | 0 |
| net_assets_previous_year_end | 30 | 5 | 78% | 63–90% | 13% | 9% | 0.176 | 0 |
| net_assets_previous_year_end | 30 | 10 | 73% | 58–88% | 11% | 16% | 0.339 | 0 |
| net_assets_previous_year_end | 30 | whole | 88% | 76–97% | 0% | 12% | 0.185 | 0 |
| net_assets_previous_year_end | 10 | 5 without the value | 0% | 0–0% | 53% | 47% | 0.554 | 0 |
| net_income_current_year_end | 30 | 0 | 40% | 24–56% | 46% | 14% | 0.386 | 0 |
| net_income_current_year_end | 30 | 1 | 38% | 23–53% | 50% | 12% | 0.571 | 0 |
| net_income_current_year_end | 30 | 2 | 34% | 20–49% | 56% | 10% | 0.571 | 0 |
| net_income_current_year_end | 30 | 5 | 36% | 21–51% | 53% | 11% | 0.532 | 0 |
| net_income_current_year_end | 30 | 10 | 33% | 19–48% | 37% | 30% | 0.725 | 0 |
| net_income_current_year_end | 30 | whole | 62% | 46–79% | 0% | 38% | 0.146 | 0 |
| net_income_current_year_end | 20 | 5 without the value | 2% | 0–5% | 78% | 20% | 0.406 | 0 |
| net_income_previous_year_end | 30 | 0 | 27% | 14–41% | 54% | 19% | 0.455 | 0 |
| net_income_previous_year_end | 30 | 1 | 30% | 16–46% | 57% | 13% | 0.524 | 1 |
| net_income_previous_year_end | 30 | 2 | 28% | 14–43% | 53% | 19% | 0.593 | 1 |
| net_income_previous_year_end | 30 | 5 | 32% | 18–49% | 50% | 18% | 0.386 | 0 |
| net_income_previous_year_end | 30 | 10 | 36% | 22–50% | 38% | 27% | 0.791 | 0 |
| net_income_previous_year_end | 30 | whole | 57% | 40–73% | 4% | 39% | 0.408 | 2 |
| net_income_previous_year_end | 23 | 5 without the value | 0% | 0–0% | 81% | 19% | 0.353 | 0 |
| event_name | 12 | 0 | 72% | 50–92% | 19% | 8% | 0.386 | - |
| event_name | 12 | 1 | 86% | 64–100% | 6% | 8% | 0.655 | - |
| event_name | 12 | 2 | 86% | 67–100% | 14% | 0% | 0.848 | - |
| event_name | 12 | 5 | 81% | 61–97% | 14% | 6% | 0.827 | - |
| event_name | 12 | 10 | 86% | 67–100% | 6% | 8% | 0.731 | - |
| event_name | 12 | whole | 75% | 53–94% | 0% | 25% | 1.763 | - |
| event_name | 11 | 5 without the value | 0% | 0–0% | 36% | 64% | 0.925 | - |
| project_name | 8 | 0 | 25% | 8–46% | 75% | 0% | 0.579 | - |
| project_name | 8 | 1 | 25% | 4–50% | 71% | 4% | 0.403 | - |
| project_name | 8 | 2 | 12% | 0–38% | 88% | 0% | 0.000 | - |
| project_name | 8 | 5 | 29% | 8–58% | 62% | 8% | 0.806 | - |
| project_name | 8 | 10 | 42% | 12–75% | 38% | 21% | 0.951 | - |
| project_name | 8 | whole | 58% | 29–88% | 4% | 38% | 1.839 | - |
| project_name | 6 | 5 without the value | 0% | 0–0% | 61% | 39% | 0.193 | - |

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
| independent_examiner_postal_code | none |
| trustee_name | 0 |
| trustee_title | 0 |
| independent_examiner_name | none |
| independent_examiner_company | none |
| examination_date | 10 |
| named_donor | none |
| named_employee | 0 |
| cash_in_hand_current_year_end | 0 |
| cash_in_hand_previous_year_end | 10 |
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
| charity_name | 30 | whole | 97% | 90–100% | 0% | 3% | 0.000 | - |
| charity_name | 26 | 5 without the value | 4% | 0–12% | 86% | 10% | 0.045 | - |
| charity_registered_number | 30 | 0 | 83% | 70–97% | 17% | 0% | 0.000 | - |
| charity_registered_number | 30 | 1 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 2 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 5 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 10 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | whole | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 5 without the value | 0% | 0–0% | 100% | 0% | 0.000 | - |
| company_number | 21 | 0 | 79% | 62–95% | 21% | 0% | 0.055 | - |
| company_number | 21 | 1 | 95% | 86–100% | 5% | 0% | 0.000 | - |
| company_number | 21 | 2 | 95% | 86–100% | 5% | 0% | 0.000 | - |
| company_number | 21 | 5 | 86% | 71–100% | 5% | 10% | 0.000 | - |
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
| bank_name | 30 | 5 | 83% | 70–97% | 6% | 11% | 0.039 | - |
| bank_name | 30 | 10 | 84% | 71–97% | 6% | 10% | 0.039 | - |
| bank_name | 30 | whole | 89% | 77–99% | 0% | 11% | 0.039 | - |
| bank_name | 29 | 5 without the value | 0% | 0–0% | 75% | 25% | 0.080 | - |
| principal_office_street_address | 30 | 0 | 84% | 71–97% | 6% | 10% | 0.077 | - |
| principal_office_street_address | 30 | 1 | 83% | 70–97% | 10% | 7% | 0.000 | - |
| principal_office_street_address | 30 | 2 | 90% | 77–100% | 3% | 7% | 0.000 | - |
| principal_office_street_address | 30 | 5 | 93% | 83–100% | 0% | 7% | 0.077 | - |
| principal_office_street_address | 30 | 10 | 99% | 97–100% | 0% | 1% | 0.077 | - |
| principal_office_street_address | 30 | whole | 87% | 73–97% | 0% | 13% | 0.077 | - |
| principal_office_street_address | 29 | 5 without the value | 0% | 0–0% | 78% | 22% | 0.040 | - |
| principal_office_city | 30 | 0 | 50% | 33–67% | 42% | 8% | 0.232 | - |
| principal_office_city | 30 | 1 | 87% | 73–97% | 0% | 13% | 0.000 | - |
| principal_office_city | 30 | 2 | 87% | 73–97% | 0% | 13% | 0.077 | - |
| principal_office_city | 30 | 5 | 87% | 73–97% | 3% | 10% | 0.039 | - |
| principal_office_city | 30 | 10 | 89% | 78–99% | 0% | 11% | 0.077 | - |
| principal_office_city | 30 | whole | 87% | 73–97% | 0% | 13% | 0.039 | - |
| principal_office_city | 24 | 5 without the value | 0% | 0–0% | 100% | 0% | 0.000 | - |
| principal_office_postal_code | 30 | 0 | 27% | 10–43% | 73% | 0% | 0.000 | - |
| principal_office_postal_code | 30 | 1 | 91% | 81–100% | 9% | 0% | 0.039 | - |
| principal_office_postal_code | 30 | 2 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| principal_office_postal_code | 30 | 5 | 97% | 90–100% | 3% | 0% | 0.000 | - |
| principal_office_postal_code | 30 | 10 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| principal_office_postal_code | 30 | whole | 97% | 90–100% | 0% | 3% | 0.039 | - |
| principal_office_postal_code | 30 | 5 without the value | 0% | 0–0% | 97% | 3% | 0.000 | - |
| independent_examiner_street_address | 30 | 0 | 23% | 10–40% | 77% | 0% | 0.000 | - |
| independent_examiner_street_address | 30 | 1 | 80% | 63–93% | 17% | 3% | 0.000 | - |
| independent_examiner_street_address | 30 | 2 | 92% | 82–100% | 3% | 4% | 0.039 | - |
| independent_examiner_street_address | 30 | 5 | 97% | 90–100% | 0% | 3% | 0.039 | - |
| independent_examiner_street_address | 30 | 10 | 93% | 83–100% | 3% | 3% | 0.077 | - |
| independent_examiner_street_address | 30 | whole | 97% | 90–100% | 0% | 3% | 0.039 | - |
| independent_examiner_street_address | 30 | 5 without the value | 0% | 0–0% | 83% | 17% | 0.000 | - |
| independent_examiner_city | 30 | 0 | 3% | 0–10% | 97% | 0% | 0.000 | - |
| independent_examiner_city | 30 | 1 | 20% | 7–37% | 80% | 0% | 0.039 | - |
| independent_examiner_city | 30 | 2 | 47% | 30–63% | 50% | 3% | 0.039 | - |
| independent_examiner_city | 30 | 5 | 83% | 70–97% | 0% | 17% | 0.039 | - |
| independent_examiner_city | 30 | 10 | 84% | 71–97% | 0% | 16% | 0.116 | - |
| independent_examiner_city | 30 | whole | 80% | 63–93% | 0% | 20% | 0.000 | - |
| independent_examiner_city | 27 | 5 without the value | 0% | 0–0% | 85% | 15% | 0.000 | - |
| independent_examiner_postal_code | 30 | 0 | 0% | 0–0% | 100% | 0% | 0.000 | - |
| independent_examiner_postal_code | 30 | 1 | 14% | 3–27% | 86% | 0% | 0.077 | - |
| independent_examiner_postal_code | 30 | 2 | 20% | 7–33% | 79% | 1% | 0.039 | - |
| independent_examiner_postal_code | 30 | 5 | 89% | 77–99% | 11% | 0% | 0.039 | - |
| independent_examiner_postal_code | 30 | 10 | 93% | 83–100% | 3% | 3% | 0.000 | - |
| independent_examiner_postal_code | 30 | whole | 100% | 100–100% | 0% | 0% | 0.000 | - |
| independent_examiner_postal_code | 30 | 5 without the value | 0% | 0–0% | 93% | 7% | 0.000 | - |
| trustee_name | 30 | 0 | 60% | 43–77% | 40% | 0% | 0.077 | - |
| trustee_name | 30 | 1 | 87% | 73–97% | 13% | 0% | 0.039 | - |
| trustee_name | 30 | 2 | 90% | 77–100% | 10% | 0% | 0.000 | - |
| trustee_name | 30 | 5 | 90% | 77–100% | 7% | 3% | 0.039 | - |
| trustee_name | 30 | 10 | 93% | 83–100% | 7% | 0% | 0.039 | - |
| trustee_name | 30 | whole | 93% | 83–100% | 3% | 3% | 0.039 | - |
| trustee_name | 30 | 5 without the value | 0% | 0–0% | 26% | 74% | 0.077 | - |
| trustee_title | 30 | 0 | 83% | 70–94% | 14% | 2% | 0.116 | - |
| trustee_title | 30 | 1 | 92% | 82–100% | 7% | 1% | 0.039 | - |
| trustee_title | 30 | 2 | 90% | 77–100% | 10% | 0% | 0.077 | - |
| trustee_title | 30 | 5 | 87% | 74–97% | 11% | 2% | 0.077 | - |
| trustee_title | 30 | 10 | 87% | 73–97% | 10% | 3% | 0.077 | - |
| trustee_title | 30 | whole | 72% | 57–87% | 6% | 22% | 0.193 | - |
| trustee_title | 25 | 5 without the value | 0% | 0–0% | 61% | 39% | 0.046 | - |
| independent_examiner_name | 30 | 0 | 57% | 37–73% | 40% | 3% | 0.077 | - |
| independent_examiner_name | 30 | 1 | 73% | 57–90% | 23% | 3% | 0.116 | - |
| independent_examiner_name | 30 | 2 | 79% | 63–92% | 13% | 8% | 0.193 | - |
| independent_examiner_name | 30 | 5 | 80% | 63–93% | 13% | 7% | 0.193 | - |
| independent_examiner_name | 30 | 10 | 80% | 63–93% | 13% | 7% | 0.116 | - |
| independent_examiner_name | 30 | whole | 80% | 63–93% | 13% | 7% | 0.000 | - |
| independent_examiner_name | 27 | 5 without the value | 0% | 0–0% | 93% | 7% | 0.000 | - |
| independent_examiner_company | 30 | 0 | 72% | 57–87% | 24% | 3% | 0.116 | - |
| independent_examiner_company | 30 | 1 | 80% | 63–93% | 7% | 13% | 0.000 | - |
| independent_examiner_company | 30 | 2 | 80% | 63–93% | 7% | 13% | 0.039 | - |
| independent_examiner_company | 30 | 5 | 82% | 68–94% | 9% | 9% | 0.077 | - |
| independent_examiner_company | 30 | 10 | 83% | 70–97% | 7% | 10% | 0.000 | - |
| independent_examiner_company | 30 | whole | 93% | 83–100% | 0% | 7% | 0.000 | - |
| independent_examiner_company | 29 | 5 without the value | 3% | 0–10% | 64% | 32% | 0.120 | - |
| examination_date | 30 | 0 | 3% | 0–10% | 97% | 0% | 0.000 | - |
| examination_date | 30 | 1 | 37% | 20–53% | 63% | 0% | 0.000 | - |
| examination_date | 30 | 2 | 37% | 20–53% | 63% | 0% | 0.000 | - |
| examination_date | 30 | 5 | 56% | 39–73% | 36% | 9% | 0.116 | - |
| examination_date | 30 | 10 | 72% | 57–87% | 14% | 13% | 0.077 | - |
| examination_date | 30 | whole | 67% | 50–83% | 17% | 17% | 0.039 | - |
| examination_date | 30 | 5 without the value | 0% | 0–0% | 100% | 0% | 0.000 | - |
| named_donor | 4 | 0 | 50% | 0–100% | 50% | 0% | 0.000 | - |
| named_donor | 4 | 1 | 75% | 25–100% | 25% | 0% | 0.000 | - |
| named_donor | 4 | 2 | 75% | 25–100% | 25% | 0% | 0.516 | - |
| named_donor | 4 | 5 | 75% | 25–100% | 25% | 0% | 0.290 | - |
| named_donor | 4 | 10 | 75% | 25–100% | 25% | 0% | 0.290 | - |
| named_donor | 4 | whole | 50% | 0–100% | 0% | 50% | 0.000 | - |
| named_donor | 4 | 5 without the value | 0% | 0–0% | 67% | 33% | 0.290 | - |
| named_employee | 3 | 0 | 0% | 0–0% | 67% | 33% | 0.000 | - |
| named_employee | 3 | 1 | 0% | 0–0% | 33% | 67% | 0.000 | - |
| named_employee | 3 | 2 | 0% | 0–0% | 33% | 67% | 0.000 | - |
| named_employee | 3 | 5 | 33% | 0–100% | 0% | 67% | 0.386 | - |
| named_employee | 3 | 10 | 33% | 0–100% | 0% | 67% | 0.000 | - |
| named_employee | 3 | whole | 33% | 0–100% | 0% | 67% | 0.386 | - |
| named_employee | 3 | 5 without the value | 0% | 0–0% | 0% | 100% | 0.689 | - |
| cash_in_hand_current_year_end | 30 | 0 | 80% | 67–93% | 20% | 0% | 0.000 | 0 |
| cash_in_hand_current_year_end | 30 | 1 | 79% | 63–92% | 20% | 1% | 0.039 | 0 |
| cash_in_hand_current_year_end | 30 | 2 | 87% | 73–97% | 10% | 3% | 0.039 | 0 |
| cash_in_hand_current_year_end | 30 | 5 | 87% | 73–97% | 3% | 10% | 0.077 | 0 |
| cash_in_hand_current_year_end | 30 | 10 | 83% | 70–97% | 7% | 10% | 0.000 | 0 |
| cash_in_hand_current_year_end | 30 | whole | 91% | 80–100% | 0% | 9% | 0.039 | 0 |
| cash_in_hand_current_year_end | 26 | 5 without the value | 8% | 0–19% | 81% | 12% | 0.079 | 0 |
| cash_in_hand_previous_year_end | 30 | 0 | 73% | 57–87% | 26% | 1% | 0.039 | 0 |
| cash_in_hand_previous_year_end | 30 | 1 | 77% | 60–90% | 17% | 7% | 0.000 | 0 |
| cash_in_hand_previous_year_end | 30 | 2 | 80% | 63–93% | 10% | 10% | 0.000 | 0 |
| cash_in_hand_previous_year_end | 30 | 5 | 87% | 73–97% | 3% | 10% | 0.039 | 0 |
| cash_in_hand_previous_year_end | 30 | 10 | 80% | 63–93% | 7% | 13% | 0.000 | 0 |
| cash_in_hand_previous_year_end | 30 | whole | 88% | 74–98% | 0% | 12% | 0.039 | 0 |
| cash_in_hand_previous_year_end | 27 | 5 without the value | 4% | 0–11% | 81% | 15% | 0.043 | 0 |
| net_assets_current_year_end | 30 | 0 | 70% | 53–87% | 27% | 3% | 0.000 | 0 |
| net_assets_current_year_end | 30 | 1 | 77% | 60–90% | 20% | 3% | 0.000 | 0 |
| net_assets_current_year_end | 30 | 2 | 73% | 57–87% | 27% | 0% | 0.000 | 0 |
| net_assets_current_year_end | 30 | 5 | 83% | 70–97% | 7% | 10% | 0.000 | 0 |
| net_assets_current_year_end | 30 | 10 | 90% | 77–100% | 3% | 7% | 0.000 | 0 |
| net_assets_current_year_end | 30 | whole | 87% | 73–97% | 0% | 13% | 0.000 | 0 |
| net_assets_current_year_end | 7 | 5 without the value | 0% | 0–0% | 57% | 43% | 0.000 | 0 |
| net_assets_previous_year_end | 30 | 0 | 57% | 40–73% | 43% | 0% | 0.000 | 0 |
| net_assets_previous_year_end | 30 | 1 | 66% | 49–81% | 28% | 7% | 0.039 | 0 |
| net_assets_previous_year_end | 30 | 2 | 77% | 60–90% | 20% | 3% | 0.000 | 0 |
| net_assets_previous_year_end | 30 | 5 | 87% | 73–97% | 13% | 0% | 0.000 | 0 |
| net_assets_previous_year_end | 30 | 10 | 90% | 80–100% | 10% | 0% | 0.000 | 0 |
| net_assets_previous_year_end | 30 | whole | 90% | 77–100% | 0% | 10% | 0.000 | 0 |
| net_assets_previous_year_end | 10 | 5 without the value | 0% | 0–0% | 90% | 10% | 0.000 | 0 |
| net_income_current_year_end | 30 | 0 | 57% | 40–73% | 32% | 11% | 0.116 | 0 |
| net_income_current_year_end | 30 | 1 | 64% | 48–81% | 30% | 6% | 0.077 | 0 |
| net_income_current_year_end | 30 | 2 | 73% | 57–87% | 24% | 2% | 0.039 | 0 |
| net_income_current_year_end | 30 | 5 | 83% | 70–97% | 7% | 10% | 0.000 | 3 |
| net_income_current_year_end | 30 | 10 | 83% | 70–97% | 3% | 13% | 0.000 | 3 |
| net_income_current_year_end | 30 | whole | 73% | 57–87% | 0% | 27% | 0.000 | 3 |
| net_income_current_year_end | 20 | 5 without the value | 0% | 0–0% | 75% | 25% | 0.000 | 0 |
| net_income_previous_year_end | 30 | 0 | 43% | 27–60% | 48% | 9% | 0.039 | 0 |
| net_income_previous_year_end | 30 | 1 | 54% | 37–72% | 41% | 4% | 0.077 | 0 |
| net_income_previous_year_end | 30 | 2 | 60% | 43–77% | 33% | 7% | 0.039 | 0 |
| net_income_previous_year_end | 30 | 5 | 77% | 60–90% | 10% | 13% | 0.000 | 0 |
| net_income_previous_year_end | 30 | 10 | 80% | 67–93% | 7% | 13% | 0.000 | 0 |
| net_income_previous_year_end | 30 | whole | 80% | 63–93% | 0% | 20% | 0.000 | 0 |
| net_income_previous_year_end | 23 | 5 without the value | 0% | 0–0% | 65% | 35% | 0.050 | 0 |
| event_name | 12 | 0 | 83% | 58–100% | 8% | 8% | 0.000 | - |
| event_name | 12 | 1 | 92% | 75–100% | 8% | 0% | 0.097 | - |
| event_name | 12 | 2 | 92% | 75–100% | 8% | 0% | 0.000 | - |
| event_name | 12 | 5 | 83% | 58–100% | 8% | 8% | 0.193 | - |
| event_name | 12 | 10 | 83% | 58–100% | 0% | 17% | 0.193 | - |
| event_name | 12 | whole | 81% | 56–100% | 0% | 19% | 0.752 | - |
| event_name | 11 | 5 without the value | 0% | 0–0% | 27% | 73% | 0.000 | - |
| project_name | 8 | 0 | 58% | 25–88% | 42% | 0% | 0.145 | - |
| project_name | 8 | 1 | 62% | 25–88% | 38% | 0% | 0.000 | - |
| project_name | 8 | 2 | 75% | 38–100% | 12% | 12% | 0.000 | - |
| project_name | 8 | 5 | 75% | 38–100% | 12% | 12% | 0.000 | - |
| project_name | 8 | 10 | 75% | 38–100% | 12% | 12% | 0.000 | - |
| project_name | 8 | whole | 42% | 12–75% | 0% | 58% | 1.064 | - |
| project_name | 6 | 5 without the value | 0% | 0–0% | 67% | 33% | 0.000 | - |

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
| principal_office_postal_code | 2 |
| independent_examiner_street_address | 2 |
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
| charity_name | 30 | 0 | 97% | 90–100% | 3% | 0% | 0.077 | - |
| charity_name | 30 | 1 | 96% | 88–100% | 3% | 1% | 0.039 | - |
| charity_name | 30 | 2 | 94% | 86–100% | 4% | 1% | 0.116 | - |
| charity_name | 30 | 5 | 100% | 100–100% | 0% | 0% | 0.039 | - |
| charity_name | 30 | 10 | 98% | 93–100% | 0% | 2% | 0.039 | - |
| charity_name | 30 | whole | 100% | 100–100% | 0% | 0% | 0.039 | - |
| charity_name | 26 | 5 without the value | 4% | 0–12% | 85% | 12% | 0.000 | - |
| charity_registered_number | 30 | 0 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 1 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 2 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 5 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 10 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | whole | 100% | 100–100% | 0% | 0% | 0.000 | - |
| charity_registered_number | 30 | 5 without the value | 0% | 0–0% | 100% | 0% | 0.000 | - |
| company_number | 21 | 0 | 56% | 35–76% | 44% | 0% | 0.055 | - |
| company_number | 21 | 1 | 98% | 95–100% | 0% | 2% | 0.055 | - |
| company_number | 21 | 2 | 90% | 76–100% | 5% | 5% | 0.000 | - |
| company_number | 21 | 5 | 95% | 86–100% | 5% | 0% | 0.000 | - |
| company_number | 21 | 10 | 92% | 81–100% | 6% | 2% | 0.110 | - |
| company_number | 21 | whole | 95% | 86–100% | 0% | 5% | 0.000 | - |
| company_number | 21 | 5 without the value | 0% | 0–0% | 95% | 5% | 0.000 | - |
| year_ended | 30 | 0 | 90% | 77–100% | 3% | 7% | 0.000 | - |
| year_ended | 30 | 1 | 90% | 77–100% | 3% | 7% | 0.000 | - |
| year_ended | 30 | 2 | 90% | 80–100% | 3% | 7% | 0.000 | - |
| year_ended | 30 | 5 | 90% | 80–100% | 3% | 7% | 0.039 | - |
| year_ended | 30 | 10 | 90% | 80–100% | 3% | 7% | 0.000 | - |
| year_ended | 30 | whole | 87% | 73–97% | 0% | 13% | 0.000 | - |
| year_ended | 27 | 5 without the value | 0% | 0–0% | 86% | 14% | 0.043 | - |
| bank_name | 30 | 0 | 93% | 83–100% | 0% | 7% | 0.039 | - |
| bank_name | 30 | 1 | 90% | 77–100% | 3% | 7% | 0.000 | - |
| bank_name | 30 | 2 | 93% | 83–100% | 0% | 7% | 0.000 | - |
| bank_name | 30 | 5 | 90% | 77–100% | 0% | 10% | 0.000 | - |
| bank_name | 30 | 10 | 90% | 77–100% | 0% | 10% | 0.039 | - |
| bank_name | 30 | whole | 90% | 77–100% | 0% | 10% | 0.000 | - |
| bank_name | 29 | 5 without the value | 0% | 0–0% | 90% | 10% | 0.000 | - |
| principal_office_street_address | 30 | 0 | 67% | 50–82% | 23% | 10% | 0.116 | - |
| principal_office_street_address | 30 | 1 | 74% | 59–89% | 22% | 3% | 0.077 | - |
| principal_office_street_address | 30 | 2 | 81% | 67–93% | 13% | 6% | 0.077 | - |
| principal_office_street_address | 30 | 5 | 93% | 83–100% | 0% | 7% | 0.077 | - |
| principal_office_street_address | 30 | 10 | 92% | 82–100% | 0% | 8% | 0.077 | - |
| principal_office_street_address | 30 | whole | 91% | 80–100% | 0% | 9% | 0.116 | - |
| principal_office_street_address | 29 | 5 without the value | 0% | 0–0% | 94% | 6% | 0.080 | - |
| principal_office_city | 30 | 0 | 78% | 62–91% | 9% | 13% | 0.116 | - |
| principal_office_city | 30 | 1 | 44% | 28–61% | 42% | 13% | 0.193 | - |
| principal_office_city | 30 | 2 | 64% | 47–80% | 26% | 10% | 0.154 | - |
| principal_office_city | 30 | 5 | 80% | 67–93% | 7% | 13% | 0.116 | - |
| principal_office_city | 30 | 10 | 83% | 70–96% | 3% | 13% | 0.154 | - |
| principal_office_city | 30 | whole | 83% | 70–94% | 2% | 14% | 0.232 | - |
| principal_office_city | 24 | 5 without the value | 0% | 0–0% | 100% | 0% | 0.000 | - |
| principal_office_postal_code | 30 | 0 | 43% | 27–60% | 57% | 0% | 0.232 | - |
| principal_office_postal_code | 30 | 1 | 89% | 78–98% | 11% | 0% | 0.116 | - |
| principal_office_postal_code | 30 | 2 | 76% | 61–89% | 24% | 0% | 0.193 | - |
| principal_office_postal_code | 30 | 5 | 92% | 82–100% | 3% | 4% | 0.039 | - |
| principal_office_postal_code | 30 | 10 | 93% | 83–100% | 3% | 3% | 0.000 | - |
| principal_office_postal_code | 30 | whole | 88% | 76–98% | 6% | 7% | 0.077 | - |
| principal_office_postal_code | 30 | 5 without the value | 0% | 0–0% | 96% | 4% | 0.039 | - |
| independent_examiner_street_address | 30 | 0 | 28% | 13–43% | 72% | 0% | 0.116 | - |
| independent_examiner_street_address | 30 | 1 | 90% | 77–100% | 7% | 3% | 0.039 | - |
| independent_examiner_street_address | 30 | 2 | 94% | 87–100% | 2% | 3% | 0.077 | - |
| independent_examiner_street_address | 30 | 5 | 97% | 90–100% | 0% | 3% | 0.000 | - |
| independent_examiner_street_address | 30 | 10 | 97% | 90–100% | 0% | 3% | 0.039 | - |
| independent_examiner_street_address | 30 | whole | 97% | 90–100% | 0% | 3% | 0.077 | - |
| independent_examiner_street_address | 30 | 5 without the value | 0% | 0–0% | 66% | 34% | 0.116 | - |
| independent_examiner_city | 30 | 0 | 8% | 0–18% | 92% | 0% | 0.039 | - |
| independent_examiner_city | 30 | 1 | 72% | 57–87% | 16% | 12% | 0.193 | - |
| independent_examiner_city | 30 | 2 | 73% | 58–88% | 18% | 9% | 0.193 | - |
| independent_examiner_city | 30 | 5 | 78% | 62–91% | 2% | 20% | 0.154 | - |
| independent_examiner_city | 30 | 10 | 80% | 66–93% | 1% | 19% | 0.077 | - |
| independent_examiner_city | 30 | whole | 83% | 70–94% | 0% | 17% | 0.154 | - |
| independent_examiner_city | 27 | 5 without the value | 9% | 0–20% | 70% | 21% | 0.119 | - |
| independent_examiner_postal_code | 30 | 0 | 39% | 24–53% | 58% | 3% | 0.348 | - |
| independent_examiner_postal_code | 30 | 1 | 20% | 9–33% | 80% | 0% | 0.193 | - |
| independent_examiner_postal_code | 30 | 2 | 36% | 20–52% | 61% | 3% | 0.039 | - |
| independent_examiner_postal_code | 30 | 5 | 93% | 83–100% | 3% | 3% | 0.039 | - |
| independent_examiner_postal_code | 30 | 10 | 100% | 100–100% | 0% | 0% | 0.000 | - |
| independent_examiner_postal_code | 30 | whole | 99% | 97–100% | 0% | 1% | 0.077 | - |
| independent_examiner_postal_code | 30 | 5 without the value | 0% | 0–0% | 87% | 13% | 0.069 | - |
| trustee_name | 30 | 0 | 97% | 90–100% | 0% | 3% | 0.000 | - |
| trustee_name | 30 | 1 | 88% | 76–98% | 9% | 3% | 0.154 | - |
| trustee_name | 30 | 2 | 90% | 77–100% | 7% | 3% | 0.146 | - |
| trustee_name | 30 | 5 | 89% | 78–98% | 8% | 3% | 0.154 | - |
| trustee_name | 30 | 10 | 89% | 77–99% | 10% | 1% | 0.077 | - |
| trustee_name | 30 | whole | 94% | 86–100% | 0% | 6% | 0.262 | - |
| trustee_name | 30 | 5 without the value | 0% | 0–0% | 23% | 77% | 0.039 | - |
| trustee_title | 30 | 0 | 78% | 62–91% | 19% | 3% | 0.077 | - |
| trustee_title | 30 | 1 | 90% | 80–100% | 7% | 3% | 0.077 | - |
| trustee_title | 30 | 2 | 73% | 57–90% | 17% | 10% | 0.039 | - |
| trustee_title | 30 | 5 | 81% | 67–93% | 13% | 6% | 0.107 | - |
| trustee_title | 30 | 10 | 86% | 72–97% | 10% | 4% | 0.146 | - |
| trustee_title | 30 | whole | 73% | 58–88% | 1% | 26% | 0.438 | - |
| trustee_title | 25 | 5 without the value | 0% | 0–0% | 64% | 36% | 0.083 | - |
| independent_examiner_name | 30 | 0 | 46% | 29–63% | 51% | 3% | 0.039 | - |
| independent_examiner_name | 30 | 1 | 71% | 54–87% | 23% | 6% | 0.077 | - |
| independent_examiner_name | 30 | 2 | 73% | 57–87% | 20% | 7% | 0.039 | - |
| independent_examiner_name | 30 | 5 | 77% | 60–90% | 17% | 7% | 0.077 | - |
| independent_examiner_name | 30 | 10 | 78% | 62–91% | 17% | 6% | 0.077 | - |
| independent_examiner_name | 30 | whole | 80% | 63–93% | 13% | 7% | 0.116 | - |
| independent_examiner_name | 27 | 5 without the value | 0% | 0–0% | 96% | 4% | 0.000 | - |
| independent_examiner_company | 30 | 0 | 80% | 67–93% | 17% | 3% | 0.000 | - |
| independent_examiner_company | 30 | 1 | 83% | 70–97% | 7% | 10% | 0.000 | - |
| independent_examiner_company | 30 | 2 | 86% | 72–97% | 6% | 9% | 0.107 | - |
| independent_examiner_company | 30 | 5 | 90% | 77–100% | 0% | 10% | 0.000 | - |
| independent_examiner_company | 30 | 10 | 89% | 77–99% | 1% | 10% | 0.039 | - |
| independent_examiner_company | 30 | whole | 93% | 83–100% | 0% | 7% | 0.000 | - |
| independent_examiner_company | 29 | 5 without the value | 3% | 0–10% | 55% | 41% | 0.222 | - |
| examination_date | 30 | 0 | 44% | 29–61% | 51% | 4% | 0.270 | - |
| examination_date | 30 | 1 | 54% | 38–71% | 46% | 0% | 0.077 | - |
| examination_date | 30 | 2 | 62% | 46–78% | 36% | 2% | 0.154 | - |
| examination_date | 30 | 5 | 60% | 43–77% | 27% | 13% | 0.000 | - |
| examination_date | 30 | 10 | 67% | 50–83% | 26% | 8% | 0.107 | - |
| examination_date | 30 | whole | 64% | 47–81% | 20% | 16% | 0.039 | - |
| examination_date | 30 | 5 without the value | 0% | 0–0% | 97% | 3% | 0.000 | - |
| named_donor | 4 | 0 | 50% | 0–100% | 50% | 0% | 0.290 | - |
| named_donor | 4 | 1 | 67% | 25–100% | 33% | 0% | 0.290 | - |
| named_donor | 4 | 2 | 50% | 0–100% | 50% | 0% | 0.000 | - |
| named_donor | 4 | 5 | 75% | 25–100% | 25% | 0% | 0.290 | - |
| named_donor | 4 | 10 | 75% | 25–100% | 25% | 0% | 0.290 | - |
| named_donor | 4 | whole | 67% | 25–100% | 8% | 25% | 1.033 | - |
| named_donor | 4 | 5 without the value | 0% | 0–0% | 75% | 25% | 0.000 | - |
| named_employee | 3 | 0 | 0% | 0–0% | 67% | 33% | 0.000 | - |
| named_employee | 3 | 1 | 22% | 0–67% | 67% | 11% | 0.386 | - |
| named_employee | 3 | 2 | 0% | 0–0% | 33% | 67% | 0.000 | - |
| named_employee | 3 | 5 | 33% | 0–100% | 0% | 67% | 0.000 | - |
| named_employee | 3 | 10 | 67% | 0–100% | 0% | 33% | 0.000 | - |
| named_employee | 3 | whole | 33% | 0–100% | 0% | 67% | 0.386 | - |
| named_employee | 3 | 5 without the value | 0% | 0–0% | 0% | 100% | 0.689 | - |
| cash_in_hand_current_year_end | 30 | 0 | 77% | 60–90% | 23% | 0% | 0.000 | 0 |
| cash_in_hand_current_year_end | 30 | 1 | 78% | 62–91% | 17% | 6% | 0.039 | 0 |
| cash_in_hand_current_year_end | 30 | 2 | 87% | 73–97% | 7% | 7% | 0.000 | 0 |
| cash_in_hand_current_year_end | 30 | 5 | 83% | 70–97% | 3% | 13% | 0.039 | 0 |
| cash_in_hand_current_year_end | 30 | 10 | 80% | 67–93% | 7% | 13% | 0.039 | 0 |
| cash_in_hand_current_year_end | 30 | whole | 90% | 77–100% | 0% | 10% | 0.000 | 0 |
| cash_in_hand_current_year_end | 26 | 5 without the value | 1% | 0–4% | 63% | 36% | 0.223 | 0 |
| cash_in_hand_previous_year_end | 30 | 0 | 77% | 60–90% | 17% | 7% | 0.000 | 0 |
| cash_in_hand_previous_year_end | 30 | 1 | 83% | 70–97% | 10% | 7% | 0.000 | 0 |
| cash_in_hand_previous_year_end | 30 | 2 | 87% | 73–97% | 10% | 3% | 0.000 | 0 |
| cash_in_hand_previous_year_end | 30 | 5 | 83% | 70–97% | 3% | 13% | 0.077 | 0 |
| cash_in_hand_previous_year_end | 30 | 10 | 77% | 60–90% | 6% | 18% | 0.039 | 0 |
| cash_in_hand_previous_year_end | 30 | whole | 87% | 73–97% | 0% | 13% | 0.000 | 0 |
| cash_in_hand_previous_year_end | 27 | 5 without the value | 0% | 0–0% | 63% | 37% | 0.172 | 0 |
| net_assets_current_year_end | 30 | 0 | 74% | 59–89% | 26% | 0% | 0.077 | 0 |
| net_assets_current_year_end | 30 | 1 | 72% | 56–87% | 27% | 1% | 0.039 | 0 |
| net_assets_current_year_end | 30 | 2 | 83% | 70–97% | 13% | 3% | 0.000 | 0 |
| net_assets_current_year_end | 30 | 5 | 90% | 80–100% | 6% | 4% | 0.039 | 0 |
| net_assets_current_year_end | 30 | 10 | 89% | 78–99% | 0% | 11% | 0.039 | 0 |
| net_assets_current_year_end | 30 | whole | 83% | 70–97% | 0% | 17% | 0.000 | 0 |
| net_assets_current_year_end | 7 | 5 without the value | 0% | 0–0% | 38% | 62% | 0.166 | 0 |
| net_assets_previous_year_end | 30 | 0 | 66% | 49–82% | 34% | 0% | 0.039 | 0 |
| net_assets_previous_year_end | 30 | 1 | 77% | 60–90% | 21% | 2% | 0.039 | 0 |
| net_assets_previous_year_end | 30 | 2 | 76% | 60–90% | 20% | 4% | 0.039 | 0 |
| net_assets_previous_year_end | 30 | 5 | 89% | 77–99% | 9% | 2% | 0.077 | 0 |
| net_assets_previous_year_end | 30 | 10 | 87% | 73–97% | 10% | 3% | 0.000 | 0 |
| net_assets_previous_year_end | 30 | whole | 90% | 77–100% | 0% | 10% | 0.000 | 0 |
| net_assets_previous_year_end | 10 | 5 without the value | 0% | 0–0% | 53% | 47% | 0.116 | 0 |
| net_income_current_year_end | 30 | 0 | 61% | 44–78% | 18% | 21% | 0.077 | 0 |
| net_income_current_year_end | 30 | 1 | 77% | 60–90% | 20% | 3% | 0.000 | 0 |
| net_income_current_year_end | 30 | 2 | 77% | 60–90% | 11% | 12% | 0.116 | 0 |
| net_income_current_year_end | 30 | 5 | 84% | 71–97% | 6% | 10% | 0.039 | 4 |
| net_income_current_year_end | 30 | 10 | 77% | 60–90% | 7% | 17% | 0.000 | 0 |
| net_income_current_year_end | 30 | whole | 73% | 57–87% | 0% | 27% | 0.000 | 3 |
| net_income_current_year_end | 20 | 5 without the value | 2% | 0–5% | 60% | 38% | 0.116 | 0 |
| net_income_previous_year_end | 30 | 0 | 60% | 43–76% | 24% | 16% | 0.232 | 0 |
| net_income_previous_year_end | 30 | 1 | 71% | 54–87% | 27% | 2% | 0.039 | 0 |
| net_income_previous_year_end | 30 | 2 | 74% | 59–90% | 14% | 11% | 0.116 | 0 |
| net_income_previous_year_end | 30 | 5 | 83% | 70–97% | 6% | 11% | 0.039 | 0 |
| net_income_previous_year_end | 30 | 10 | 81% | 67–93% | 6% | 13% | 0.039 | 0 |
| net_income_previous_year_end | 30 | whole | 78% | 62–91% | 0% | 22% | 0.077 | 0 |
| net_income_previous_year_end | 23 | 5 without the value | 4% | 0–13% | 62% | 33% | 0.050 | 0 |
| event_name | 12 | 0 | 89% | 72–100% | 8% | 3% | 0.097 | - |
| event_name | 12 | 1 | 92% | 75–100% | 8% | 0% | 0.097 | - |
| event_name | 12 | 2 | 92% | 75–100% | 8% | 0% | 0.097 | - |
| event_name | 12 | 5 | 92% | 75–100% | 0% | 8% | 0.634 | - |
| event_name | 12 | 10 | 83% | 58–100% | 0% | 17% | 0.386 | - |
| event_name | 12 | whole | 78% | 56–100% | 0% | 22% | 1.440 | - |
| event_name | 11 | 5 without the value | 0% | 0–0% | 24% | 76% | 0.481 | - |
| project_name | 8 | 0 | 50% | 12–88% | 38% | 12% | 0.145 | - |
| project_name | 8 | 1 | 75% | 50–100% | 17% | 8% | 0.435 | - |
| project_name | 8 | 2 | 83% | 58–100% | 17% | 0% | 0.290 | - |
| project_name | 8 | 5 | 67% | 33–92% | 17% | 17% | 0.869 | - |
| project_name | 8 | 10 | 71% | 38–96% | 0% | 29% | 0.806 | - |
| project_name | 8 | whole | 62% | 25–100% | 0% | 38% | 2.066 | - |
| project_name | 6 | 5 without the value | 0% | 0–0% | 56% | 44% | 0.579 | - |

Minimal context (lines above and below the value):

| Field | Minimal context |
|---|---|
| charity_name | 0 |
| charity_registered_number | 0 |
| company_number | 1 |
| year_ended | 0 |
| bank_name | 0 |
| principal_office_street_address | 5 |
| principal_office_city | 5 |
| principal_office_postal_code | 1 |
| independent_examiner_street_address | 2 |
| independent_examiner_city | 10 |
| independent_examiner_postal_code | 10 |
| trustee_name | 0 |
| trustee_title | 0 |
| independent_examiner_name | 5 |
| independent_examiner_company | 5 |
| examination_date | 2 |
| named_donor | 1 |
| named_employee | 5 |
| cash_in_hand_current_year_end | 2 |
| cash_in_hand_previous_year_end | 1 |
| net_assets_current_year_end | 2 |
| net_assets_previous_year_end | 5 |
| net_income_current_year_end | 1 |
| net_income_previous_year_end | 2 |
| event_name | 0 |
| project_name | 1 |

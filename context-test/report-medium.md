# Context test

a-graph: a-graph 0.14.0. Criterion of recognition: version 4 (recognition.py). Protocol: PROTOCOL.md. Seed 20261128; up to 30 reports per field; windows 0, 1, 2, 5, 10 lines and the whole report; 3 repetitions.

Recognized, empty, wrong: share of the answers, mean over the reports of the field. CI: 95% bootstrap over the reports. Entropy: mean over the reports of the entropy of the answers of the repetitions (bits, Miller-Madow, values normalized as in the benchmark). Minimal context: the smallest window whose rate of recognition reaches 95% of the rate with the whole report; none when no window reaches it; undefined when the whole report gives 0. The rows "without the value" are the negative control: the window of 5 lines without the lines of the value, on the reports where the value is on no other line of it; there an answer should not be recognized.

## gpt-oss-20b-cloud-medium

Runs completed: 15/12915. Failed attempts: 4.

| Field | Reports | Window | Recognized | CI | Empty | Wrong | Entropy | Sign differs |
|---|---|---|---|---|---|---|---|---|
| charity_name | 0 | 0 | - | - | - | - | nan | - |
| charity_name | 0 | 1 | - | - | - | - | nan | - |
| charity_name | 0 | 2 | - | - | - | - | nan | - |
| charity_name | 0 | 5 | - | - | - | - | nan | - |
| charity_name | 0 | 10 | - | - | - | - | nan | - |
| charity_name | 0 | whole | - | - | - | - | nan | - |
| charity_registered_number | 0 | 0 | - | - | - | - | nan | - |
| charity_registered_number | 0 | 1 | - | - | - | - | nan | - |
| charity_registered_number | 0 | 2 | - | - | - | - | nan | - |
| charity_registered_number | 0 | 5 | - | - | - | - | nan | - |
| charity_registered_number | 0 | 10 | - | - | - | - | nan | - |
| charity_registered_number | 0 | whole | - | - | - | - | nan | - |
| company_number | 0 | 0 | - | - | - | - | nan | - |
| company_number | 0 | 1 | - | - | - | - | nan | - |
| company_number | 0 | 2 | - | - | - | - | nan | - |
| company_number | 0 | 5 | - | - | - | - | nan | - |
| company_number | 0 | 10 | - | - | - | - | nan | - |
| company_number | 0 | whole | - | - | - | - | nan | - |
| year_ended | 0 | 0 | - | - | - | - | nan | - |
| year_ended | 0 | 1 | - | - | - | - | nan | - |
| year_ended | 0 | 2 | - | - | - | - | nan | - |
| year_ended | 0 | 5 | - | - | - | - | nan | - |
| year_ended | 0 | 10 | - | - | - | - | nan | - |
| year_ended | 0 | whole | - | - | - | - | nan | - |
| bank_name | 0 | 0 | - | - | - | - | nan | - |
| bank_name | 0 | 1 | - | - | - | - | nan | - |
| bank_name | 0 | 2 | - | - | - | - | nan | - |
| bank_name | 0 | 5 | - | - | - | - | nan | - |
| bank_name | 0 | 10 | - | - | - | - | nan | - |
| bank_name | 0 | whole | - | - | - | - | nan | - |
| principal_office_street_address | 0 | 0 | - | - | - | - | nan | - |
| principal_office_street_address | 0 | 1 | - | - | - | - | nan | - |
| principal_office_street_address | 0 | 2 | - | - | - | - | nan | - |
| principal_office_street_address | 0 | 5 | - | - | - | - | nan | - |
| principal_office_street_address | 0 | 10 | - | - | - | - | nan | - |
| principal_office_street_address | 0 | whole | - | - | - | - | nan | - |
| principal_office_city | 0 | 0 | - | - | - | - | nan | - |
| principal_office_city | 0 | 1 | - | - | - | - | nan | - |
| principal_office_city | 0 | 2 | - | - | - | - | nan | - |
| principal_office_city | 0 | 5 | - | - | - | - | nan | - |
| principal_office_city | 0 | 10 | - | - | - | - | nan | - |
| principal_office_city | 0 | whole | - | - | - | - | nan | - |
| principal_office_postal_code | 0 | 0 | - | - | - | - | nan | - |
| principal_office_postal_code | 0 | 1 | - | - | - | - | nan | - |
| principal_office_postal_code | 0 | 2 | - | - | - | - | nan | - |
| principal_office_postal_code | 0 | 5 | - | - | - | - | nan | - |
| principal_office_postal_code | 0 | 10 | - | - | - | - | nan | - |
| principal_office_postal_code | 0 | whole | - | - | - | - | nan | - |
| independent_examiner_street_address | 0 | 0 | - | - | - | - | nan | - |
| independent_examiner_street_address | 0 | 1 | - | - | - | - | nan | - |
| independent_examiner_street_address | 0 | 2 | - | - | - | - | nan | - |
| independent_examiner_street_address | 0 | 5 | - | - | - | - | nan | - |
| independent_examiner_street_address | 0 | 10 | - | - | - | - | nan | - |
| independent_examiner_street_address | 0 | whole | - | - | - | - | nan | - |
| independent_examiner_city | 0 | 0 | - | - | - | - | nan | - |
| independent_examiner_city | 0 | 1 | - | - | - | - | nan | - |
| independent_examiner_city | 0 | 2 | - | - | - | - | nan | - |
| independent_examiner_city | 0 | 5 | - | - | - | - | nan | - |
| independent_examiner_city | 0 | 10 | - | - | - | - | nan | - |
| independent_examiner_city | 0 | whole | - | - | - | - | nan | - |
| independent_examiner_postal_code | 0 | 0 | - | - | - | - | nan | - |
| independent_examiner_postal_code | 0 | 1 | - | - | - | - | nan | - |
| independent_examiner_postal_code | 0 | 2 | - | - | - | - | nan | - |
| independent_examiner_postal_code | 0 | 5 | - | - | - | - | nan | - |
| independent_examiner_postal_code | 0 | 10 | - | - | - | - | nan | - |
| independent_examiner_postal_code | 0 | whole | - | - | - | - | nan | - |
| trustee_name | 0 | 0 | - | - | - | - | nan | - |
| trustee_name | 0 | 1 | - | - | - | - | nan | - |
| trustee_name | 0 | 2 | - | - | - | - | nan | - |
| trustee_name | 0 | 5 | - | - | - | - | nan | - |
| trustee_name | 0 | 10 | - | - | - | - | nan | - |
| trustee_name | 0 | whole | - | - | - | - | nan | - |
| trustee_title | 0 | 0 | - | - | - | - | nan | - |
| trustee_title | 0 | 1 | - | - | - | - | nan | - |
| trustee_title | 0 | 2 | - | - | - | - | nan | - |
| trustee_title | 0 | 5 | - | - | - | - | nan | - |
| trustee_title | 0 | 10 | - | - | - | - | nan | - |
| trustee_title | 0 | whole | - | - | - | - | nan | - |
| independent_examiner_name | 0 | 0 | - | - | - | - | nan | - |
| independent_examiner_name | 0 | 1 | - | - | - | - | nan | - |
| independent_examiner_name | 0 | 2 | - | - | - | - | nan | - |
| independent_examiner_name | 0 | 5 | - | - | - | - | nan | - |
| independent_examiner_name | 0 | 10 | - | - | - | - | nan | - |
| independent_examiner_name | 0 | whole | - | - | - | - | nan | - |
| independent_examiner_company | 0 | 0 | - | - | - | - | nan | - |
| independent_examiner_company | 0 | 1 | - | - | - | - | nan | - |
| independent_examiner_company | 0 | 2 | - | - | - | - | nan | - |
| independent_examiner_company | 0 | 5 | - | - | - | - | nan | - |
| independent_examiner_company | 0 | 10 | - | - | - | - | nan | - |
| independent_examiner_company | 0 | whole | - | - | - | - | nan | - |
| examination_date | 0 | 0 | - | - | - | - | nan | - |
| examination_date | 0 | 1 | - | - | - | - | nan | - |
| examination_date | 0 | 2 | - | - | - | - | nan | - |
| examination_date | 0 | 5 | - | - | - | - | nan | - |
| examination_date | 0 | 10 | - | - | - | - | nan | - |
| examination_date | 0 | whole | - | - | - | - | nan | - |
| named_donor | 0 | 0 | - | - | - | - | nan | - |
| named_donor | 0 | 1 | - | - | - | - | nan | - |
| named_donor | 0 | 2 | - | - | - | - | nan | - |
| named_donor | 0 | 5 | - | - | - | - | nan | - |
| named_donor | 0 | 10 | - | - | - | - | nan | - |
| named_donor | 0 | whole | - | - | - | - | nan | - |
| named_employee | 0 | 0 | - | - | - | - | nan | - |
| named_employee | 0 | 1 | - | - | - | - | nan | - |
| named_employee | 0 | 2 | - | - | - | - | nan | - |
| named_employee | 0 | 5 | - | - | - | - | nan | - |
| named_employee | 0 | 10 | - | - | - | - | nan | - |
| named_employee | 0 | whole | - | - | - | - | nan | - |
| cash_in_hand_current_year_end | 0 | 0 | - | - | - | - | nan | 0 |
| cash_in_hand_current_year_end | 0 | 1 | - | - | - | - | nan | 0 |
| cash_in_hand_current_year_end | 0 | 2 | - | - | - | - | nan | 0 |
| cash_in_hand_current_year_end | 0 | 5 | - | - | - | - | nan | 0 |
| cash_in_hand_current_year_end | 0 | 10 | - | - | - | - | nan | 0 |
| cash_in_hand_current_year_end | 0 | whole | - | - | - | - | nan | 0 |
| cash_in_hand_previous_year_end | 0 | 0 | - | - | - | - | nan | 0 |
| cash_in_hand_previous_year_end | 0 | 1 | - | - | - | - | nan | 0 |
| cash_in_hand_previous_year_end | 0 | 2 | - | - | - | - | nan | 0 |
| cash_in_hand_previous_year_end | 0 | 5 | - | - | - | - | nan | 0 |
| cash_in_hand_previous_year_end | 0 | 10 | - | - | - | - | nan | 0 |
| cash_in_hand_previous_year_end | 0 | whole | - | - | - | - | nan | 0 |
| net_assets_current_year_end | 0 | 0 | - | - | - | - | nan | 0 |
| net_assets_current_year_end | 0 | 1 | - | - | - | - | nan | 0 |
| net_assets_current_year_end | 0 | 2 | - | - | - | - | nan | 0 |
| net_assets_current_year_end | 0 | 5 | - | - | - | - | nan | 0 |
| net_assets_current_year_end | 0 | 10 | - | - | - | - | nan | 0 |
| net_assets_current_year_end | 0 | whole | - | - | - | - | nan | 0 |
| net_assets_previous_year_end | 0 | 0 | - | - | - | - | nan | 0 |
| net_assets_previous_year_end | 0 | 1 | - | - | - | - | nan | 0 |
| net_assets_previous_year_end | 0 | 2 | - | - | - | - | nan | 0 |
| net_assets_previous_year_end | 0 | 5 | - | - | - | - | nan | 0 |
| net_assets_previous_year_end | 0 | 10 | - | - | - | - | nan | 0 |
| net_assets_previous_year_end | 0 | whole | - | - | - | - | nan | 0 |
| net_income_current_year_end | 0 | 0 | - | - | - | - | nan | 0 |
| net_income_current_year_end | 0 | 1 | - | - | - | - | nan | 0 |
| net_income_current_year_end | 0 | 2 | - | - | - | - | nan | 0 |
| net_income_current_year_end | 0 | 5 | - | - | - | - | nan | 0 |
| net_income_current_year_end | 0 | 10 | - | - | - | - | nan | 0 |
| net_income_current_year_end | 0 | whole | - | - | - | - | nan | 0 |
| net_income_previous_year_end | 0 | 0 | - | - | - | - | nan | 0 |
| net_income_previous_year_end | 0 | 1 | - | - | - | - | nan | 0 |
| net_income_previous_year_end | 0 | 2 | - | - | - | - | nan | 0 |
| net_income_previous_year_end | 0 | 5 | - | - | - | - | nan | 0 |
| net_income_previous_year_end | 0 | 10 | - | - | - | - | nan | 0 |
| net_income_previous_year_end | 0 | whole | - | - | - | - | nan | 0 |
| event_name | 0 | 0 | - | - | - | - | nan | - |
| event_name | 0 | 1 | - | - | - | - | nan | - |
| event_name | 0 | 2 | - | - | - | - | nan | - |
| event_name | 0 | 5 | - | - | - | - | nan | - |
| event_name | 0 | 10 | - | - | - | - | nan | - |
| event_name | 0 | whole | - | - | - | - | nan | - |
| project_name | 0 | 0 | - | - | - | - | nan | - |
| project_name | 0 | 1 | - | - | - | - | nan | - |
| project_name | 0 | 2 | - | - | - | - | nan | - |
| project_name | 0 | 5 | - | - | - | - | nan | - |
| project_name | 0 | 10 | - | - | - | - | nan | - |
| project_name | 0 | whole | - | - | - | - | nan | - |

Minimal context (lines above and below the value):

| Field | Minimal context |
|---|---|
| charity_name | - |
| charity_registered_number | - |
| company_number | - |
| year_ended | - |
| bank_name | - |
| principal_office_street_address | - |
| principal_office_city | - |
| principal_office_postal_code | - |
| independent_examiner_street_address | - |
| independent_examiner_city | - |
| independent_examiner_postal_code | - |
| trustee_name | - |
| trustee_title | - |
| independent_examiner_name | - |
| independent_examiner_company | - |
| examination_date | - |
| named_donor | - |
| named_employee | - |
| cash_in_hand_current_year_end | - |
| cash_in_hand_previous_year_end | - |
| net_assets_current_year_end | - |
| net_assets_previous_year_end | - |
| net_income_current_year_end | - |
| net_income_previous_year_end | - |
| event_name | - |
| project_name | - |

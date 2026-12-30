# Data source

Everything the dashboard reports starts here. This page records where the data came from, what
period it covers, how much of it there is, and what the licence allows.

| | |
|---|---|
| Dataset | Teen mental health and social media use, one CSV |
| Publisher | Not recorded in the repository |
| Link | None recorded |
| Licence | Not recorded |
| Period | A single snapshot with no dates in the file |
| Size | 1,200 records, 13 fields |
| Grain | One row per teen |
| Provenance status | Not recorded. A public Kaggle file named `Teen_Mental_Health_Dataset.csv` also holds 1,200 records, which suggests a match, but the repository does not name it, so it is not claimed |

**Fields:** age, gender, daily social media hours, platform used, sleep hours, screen time before sleep, academic performance, physical activity, social interaction level, stress, anxiety, addiction and a depression flag.

## What is in this repository

The CSV, the notebook, the SQL view, the four-page Power BI report with its screenshots and the static page.

## What is not in this repository

Where the survey came from: no publisher, no sample design, no collection method.

## Known limits of the source

- Stress, anxiety and addiction are ordinal scores whose scale is not defined in the file.
- `depression_label` is a binary flag with no stated derivation and a 3% positive rate.
- One snapshot, no time dimension: nothing here shows change or cause.
- Near-zero correlations describe this file, not teenagers in general.

*Source page checked 30 December 2026. If a line above says the source is not recorded, that is the honest
state of the repository: it is not a gap to fill with a guess.*

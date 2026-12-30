# Data quality checks

**Run of record:** a fresh run on 30 December 2026 against `Data/Teen_Mental_Health_Dataset.csv`.

**Method:** pandas read of the CSV, then duplicate, missing, range, group-count and correlation checks.

| # | Check | What it tests | Result |
|---:|---|---|---|
| 1 | Row count | teens in the file | 1,200 |
| 2 | Duplicate rows | exact duplicate rows | 0 |
| 3 | Missing cells | nulls anywhere | 0 |
| 4 | Group counts | `platform_usage` | Instagram 411, TikTok 398, both 391 |
| 5 | Means | the four headline averages | 4.54 h daily use, 6.45 h sleep, stress 5.45, academic performance 2.99 |
| 6 | Correlation, sleep | daily hours against sleep hours | r = -0.009 |
| 7 | Correlation, stress | daily hours against stress | r = 0.031 |
| 8 | Correlation, grades | daily hours against academic performance | r = 0.013 |
| 9 | Depression flag | `depression_label` | 3% positive (about 36 records) |
| 10 | Scale check | ordinal fields | stress, anxiety and addiction run 1-10 as self-reported scores with no stated derivation |

## What these checks mean

The correlations are computed and shown rather than skipped, because the honest result is the flat line: in this file, more daily use does not move sleep, stress or grades. That is a statement about the file, and the page says so.

## What is not checked

- No source or licence, so the data cannot be cited.
- No clinical validation of the mental-health fields.
- No time dimension, so no trend or causal claim is possible.

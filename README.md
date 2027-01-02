<div align="center">
  <img src="assets/hero.svg" alt="Social Pulse: 1,200 teens, 4.54 hours of daily social media, 6.45 hours of sleep, and a depression flag on 3 percent of the sample" width="100%" />
</div>

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.0%2B-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQL Server](https://img.shields.io/badge/SQL_Server-T--SQL-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-4--page_report-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)

![Teens](https://img.shields.io/badge/teens-1%2C200-8b5cf6?style=for-the-badge)
![Daily use](https://img.shields.io/badge/daily_use-4.54_h-8b5cf6?style=for-the-badge)
![Sleep](https://img.shields.io/badge/sleep-6.45_h-8b5cf6?style=for-the-badge)
![Flagged](https://img.shields.io/badge/depression_flag-3.0%25-8b5cf6?style=for-the-badge)

</div>

<p align="center">
  Screen time, sleep, stress, anxiety, grades and social interaction for 1,200 teenagers, in one file with 13 fields.
  The interesting part is not the averages, it is how flat the relationships turn out: daily use correlates with sleep at
  <b>-0.01</b> and with grades at <b>0.01</b>. Every number below is computed from
  <code>Data/Teen_Mental_Health_Dataset.csv</code>.
</p>

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/Social-Pulse-Teen-Mental-Health-Analytics/"><b>Live dashboard</b></a>
  &nbsp;·&nbsp;
  <a href="docs/DATA_SOURCE.md">Data source</a>
  &nbsp;·&nbsp;
  <a href="docs/DATA_QUALITY_CHECKS.md">Data quality checks</a>
  &nbsp;·&nbsp;
  <a href="docs/RUNBOOK.md">Runbook</a>
  &nbsp;·&nbsp;
  <a href="docs/ARCHITECTURE.svg">Architecture</a>
</p>

## Contents

| | |
|---|---|
| [The numbers at a glance](#the-numbers-at-a-glance) | The whole sample in one table |
| [What the data says](#what-the-data-says) | Eight findings, each with a chart |
| [The dashboard](#the-dashboard) | The live page and the Power BI report |
| [How it works](#how-it-works) | Pipeline, files, quickstart |
| [Data quality](#data-quality) | What the checks found |
| [What this does not claim](#what-this-does-not-claim) | Provenance and the limits of the numbers |

## The numbers at a glance

| Metric | Value |
|---|---|
| Teens in the file | **1,200** rows, 13 fields, no missing cells, no duplicate rows |
| Age | mean 15.93, range 13 to 19 |
| Gender as recorded | male 615, female 585 |
| Daily social media use | mean **4.54 h**, range 1 to 8, **28%** above 6 h |
| Sleep | mean **6.45 h**, **60%** under 7 h, **40%** under 6 h |
| Screen time before bed | mean 1.74 h, **36.8%** above 2 h |
| Academic performance | mean 2.99 on a 0 to 4 scale |
| Stress / anxiety / addiction | 5.45 / 5.64 / 5.56, all self-rated 1 to 10 |
| Depression flag | **3.0%**, 36 of 1,200 |
| Platform as recorded | Instagram 411, TikTok 398, both 391 |
| Social interaction | medium 416, low 415, high 369 |
| Strongest correlation with daily hours | the depression flag at **0.175**; everything else is under 0.04 |

## What the data says

### 1. Four and a half hours a day

<img src="assets/usage-distribution.png" alt="Distribution of daily social media hours across 1,200 teens, mean 4.54 hours, 28 percent above 6 hours" width="100%" />

Daily use runs from 1 to 8 hours with a mean of 4.54 and a median close to it, so the distribution is close to flat rather than clustered at one end. 28% of the sample is above 6 hours a day, which is the group most of the rest of this page compares against the rest.

### 2. Most of them sleep less than seven hours

<img src="assets/sleep-distribution.png" alt="Distribution of sleep hours across 1,200 teens, mean 6.45 hours, 60 percent under 7 hours" width="100%" />

Mean sleep is 6.45 hours. 60% of the sample reports under 7 hours and 40% reports under 6. Those figures are the sample's own self-reports, and the file has no time dimension, so nothing here says whether sleep got shorter.

### 3. Three platforms, one behaviour

<img src="assets/platform-split.png" alt="Platform split and average daily hours: Instagram 411, TikTok 398, both 391, with 4.56, 4.53 and 4.52 hours" width="100%" />

Instagram is the most common single platform at 411 teens, TikTok is 398, and 391 use both. What matters is the second half of the chart: average daily hours are 4.56, 4.53 and 4.52. The three groups are 0.04 hours apart, which is about two and a half minutes, so in this file the platform a teen names has nothing to do with how long they use it.

### 4. Nothing moves with usage, except the flag

<img src="assets/correlations.png" alt="Correlation of daily hours with each field: depression flag 0.175, screen time before bed 0.036, stress 0.031, anxiety 0.028, grades 0.013, sleep -0.009, addiction -0.025" width="100%" />

Daily hours against each numeric field: sleep -0.009, academic performance 0.013, anxiety 0.028, stress 0.031, addiction -0.025, screen time before bed 0.036, and the depression flag 0.175. Every value except the flag is under 0.04, which for 1,200 rows is noise. This chart is the honest core of the project: the file contains the variables for the usual story and the usual story is not in it.

### 5. The heavy users are not the tired ones

<img src="assets/usage-buckets.png" alt="Sleep, stress and grades by usage bucket: sleep 6.56, 6.39, 6.42, 6.49 hours across 1-2, 2-4, 4-6 and 6-8 hour groups" width="100%" />

Split into four buckets of daily use (1-2 h, 2-4 h, 4-6 h, 6-8 h, with 172, 356, 336 and 336 teens), mean sleep is 6.56, 6.39, 6.42 and 6.49 hours. Mean stress is 5.61, 5.26, 5.24 and 5.77 and mean grades are 3.02, 2.99, 2.95 and 3.02. The heaviest bucket does not sleep least and does not score lowest. Reporting a correlation would be the wrong move here; the table is the result.

### 6. Social interaction changes almost nothing either

<img src="assets/interaction-levels.png" alt="Mean stress, anxiety and addiction by social interaction level: stress 5.35, 5.48, 5.51 across low, medium and high" width="100%" />

Grouped by self-reported interaction level, stress is 5.35, 5.48 and 5.51, anxiety is 5.53, 5.69 and 5.70, and addiction is 5.47, 5.64 and 5.59 across low, medium and high. The medium group is the largest at 416 teens and the high group the smallest at 369. The direction is faintly upward for stress and anxiety, and at these differences with these group sizes it is not worth calling a pattern.

### 7. A flat line through 1,200 points

<img src="assets/usage-vs-sleep.png" alt="Scatter of daily usage against sleep hours for 1,200 teens with a least-squares fit, slope -0.007 hours" width="100%" />

The least-squares fit through daily usage against sleep is -0.007 hours of sleep per hour of use, about 25 seconds. Over the full 7-hour span of the x-axis that is roughly three minutes of sleep. The scatter is a rectangle: the points fill the plot evenly, which is what a file with no relationship between two fields looks like.

### 8. The depression flag is the one field that moves

<img src="assets/depression-by-usage.png" alt="Share of teens carrying the depression flag by usage bucket: 0.0, 0.0, 2.7 and 6.5 percent" width="100%" />

36 of the 1,200 teens carry the depression flag, and they are not spread evenly: 0 of 172 in the 1-2 hour bucket, 0 of 356 in 2-4, 9 of 336 (2.7%) in 4-6 and 22 of 336 (6.5%) in 6-8. That is the only field in the file with a visible gradient, and it is a 36-case result, so the honest reading is that it is worth noting and not worth building a conclusion on. The two zeros below 4 hours are also a suspicious shape for a real survey.

### Also worth knowing

- **The gender split is close to even.** male 615, female 585, and the field holds only those two values, so it is the file's own coding rather than something derived.
- **Screen time before bed is its own field.** Mean 1.74 hours, with 36.8% of teens above 2 hours. It correlates with daily use at 0.036, so in this file the evening screen time is not simply a slice of the daily total.
- **The three mental-health scales sit close together.** Stress 5.45, anxiety 5.64 and addiction 5.56 on a 1 to 10 self-rating, each with a similar spread. They are ordinal self-reports and the file does not define the scale points.
- **Grades are near the top of their range.** Academic performance averages 2.99 on a 0 to 4 scale, and the buckets stay between 2.95 and 3.02, so there is almost no between-group variation to explain.

## The dashboard

The static page at **[almdawyabrahym0-pixel.github.io/Social-Pulse-Teen-Mental-Health-Analytics](https://almdawyabrahym0-pixel.github.io/Social-Pulse-Teen-Mental-Health-Analytics/)** shows every card and chart with filters for platform, gender and interaction level.

<p align="center">
  <img src="Dashboard/Screens/web_overview.png" alt="Social Pulse dashboard, live page: daily usage, sleep, stress and academic performance averages" width="49%" />
  <img src="Dashboard/Screens/web_detail.png" alt="Social Pulse dashboard, live page: usage and sleep scatter with a flat line, stress and anxiety by platform, screen time before bed" width="49%" />
</p>

`Dashboard/Dashboard.pbix` is the four-page Power BI report (Cover, Overview, Lifestyle, Recommendations) with the same measures, and its page screenshots are in `Dashboard/Screens/`.

## How it works

<img src="docs/ARCHITECTURE.svg" alt="Social Pulse architecture: one CSV of 1,200 teens, pandas notebook, SQL Server view, four-page Power BI report and static page" width="100%" />

The file is a single snapshot with no time dimension, so the report compares groups rather than trends: platform against platform, interaction level against interaction level, usage bucket against usage bucket. Where the data shows no relationship, the page says so instead of drawing a line through it.

`Python/Python_script.ipynb` cleans `Data/Teen_Mental_Health_Dataset.csv` in pandas and loads it into SQL Server with SQLAlchemy; `SQL/VIEW.sql` creates `vw_SocialMedia_MentalHealth_Analysis` with per-platform counts and averages; `Dashboard/Dashboard.pbix` is the four-page Power BI report; `index.html` is the static page for GitHub Pages.

```
.
├── Data/Teen_Mental_Health_Dataset.csv   The single source file
├── Python/Python_script.ipynb            Cleaning, checks and the SQL Server load
├── SQL/VIEW.sql                          vw_SocialMedia_MentalHealth_Analysis
├── Dashboard/Dashboard.pbix              Four-page Power BI report
├── Dashboard/Screens/                    Screenshots of the report and the live page
├── index.html                            Static page for GitHub Pages
├── docs/                                 Source, quality checks, runbook, architecture
├── assets/                               The eight charts in this README
└── scripts/check_repo.py                 Re-checks the data and the documentation contract
```

### Quickstart

```bash
git clone https://github.com/almdawyabrahym0-pixel/Social-Pulse-Teen-Mental-Health-Analytics.git
cd Social-Pulse-Teen-Mental-Health-Analytics

pip install pandas jupyter sqlalchemy pyodbc
jupyter notebook Python/Python_script.ipynb   # cleans Data/ and loads the SQL Server view
```

Then open `index.html` in a browser, or run `python scripts/check_repo.py` to re-check the row count, the nulls and the documentation contract in one command. The SQL Server load and the Power BI rebuild are in [`docs/RUNBOOK.md`](docs/RUNBOOK.md).

### Stack

| Piece | Role |
|---|---|
| Python 3.11 + pandas | Cleaning, the group comparisons, the correlations |
| Jupyter | The notebook that does it |
| SQL Server (T-SQL) | `vw_SocialMedia_MentalHealth_Analysis` with per-platform counts and averages |
| Power BI | Four-page report with slicers |
| Plotly (in `index.html`) | The static page on GitHub Pages |
| matplotlib | The charts in this README |

## Data quality

Run of record: a fresh run on 30 December 2026 against `Data/Teen_Mental_Health_Dataset.csv`.

- **Row count**: 1,200 teens, 13 fields.
- **Duplicate rows**: 0.
- **Missing cells**: 0 anywhere in the file.
- **Group counts**: Instagram 411, TikTok 398, both 391; interaction level medium 416, low 415, high 369.
- **Means**: 4.54 h daily use, 6.45 h sleep, stress 5.45, academic performance 2.99.
- **Correlations with daily hours**: sleep -0.009, stress 0.031, grades 0.013, depression flag 0.175.
- **Depression flag**: 3% positive, 36 records.
- **Scale check**: stress, anxiety and addiction run 1 to 10 as self-reported scores with no stated derivation.

Every check, with its method and what it does not cover, is in [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md).

## What this does not claim

- **The provenance of the data is not recorded.** The repository names no publisher, no survey and no download date for the file. A public Kaggle file with the same name and the same 1,200 records exists, which suggests a match, but this repository does not name it, so it is not claimed. The gap is recorded in [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md).
- **No clinical claim.** `depression_label` is a binary flag with no stated derivation, and stress, anxiety and addiction are ordinal self-ratings. None of them is a diagnosis, and nothing here should be read as one.
- **No causal claim, in either direction.** The correlations are near zero and they are reported as near zero. The file cannot say whether screen time affects sleep or sleep affects screen time, and with these numbers it does not show either.
- **No trend.** One snapshot, no dates, no second wave. Every statement above is about this file on its own.
- **No claim about teenagers in general.** 1,200 rows with no recorded sample design is not a population. The numbers describe the rows.
- **The flag's gradient is a small-count result.** 36 positive cases spread over four buckets means the top bucket holds 22 of them; a different sample would move that line.
- **The charts are mine.** The bucket edges (1-2, 2-4, 4-6, 6-8 hours) and the correlation choices are analysis decisions, not fields in the file.

## Documentation

| File | What it holds |
|---|---|
| [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) | The file, its grain, and what is not recorded |
| [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md) | Every check and its result |
| [`docs/RUNBOOK.md`](docs/RUNBOOK.md) | Setup, data, pipeline, SQL load and Power BI rebuild |
| [`docs/ARCHITECTURE.svg`](docs/ARCHITECTURE.svg) | The pipeline, end to end |

## Credits

Built by **Ibrahim Al-Maadawi** (D.A. HEMA). Data: `Data/Teen_Mental_Health_Dataset.csv`, provenance unrecorded. No licence file is included in this repository.

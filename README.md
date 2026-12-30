<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&duration=2600&pause=900&color=E11D48&center=true&vCenter=true&width=760&height=44&lines=Social+Pulse%3A+Teen+Mental+Health" alt="Social Pulse: Teen Mental Health" />
</p>

<p align="center">
  Social media use, sleep, stress and grades across 1,200 teens, compared side by side in a dashboard that filters every card and chart.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-121828?style=for-the-badge&logo=python&logoColor=e11d48" alt="Python" />
  <img src="https://img.shields.io/badge/SQL_Server-121828?style=for-the-badge&logo=microsoftsqlserver&logoColor=e11d48" alt="SQL Server" />
  <img src="https://img.shields.io/badge/Power_BI-121828?style=for-the-badge&logo=powerbi&logoColor=e11d48" alt="Power BI" />
  <a href="https://almdawyabrahym0-pixel.github.io/Social-Pulse-Teen-Mental-Health-Analytics/"><img src="https://img.shields.io/badge/Live_dashboard-e11d48?style=for-the-badge&logo=githubpages&logoColor=white" alt="Live dashboard" /></a>
</p>

## The business problem

- **How much time these teens spend.** Across the 1,200 records, daily social media use averages 4.54 hours and sleep averages 6.45 hours.
- **Which platform dominates.** Instagram is the most common single platform (411 teens), TikTok is close behind (398), and 391 use both.
- **What the numbers say about the link.** Daily usage correlates at about zero with sleep (r = -0.01), stress (0.03) and academic performance (0.01), so the report shows the comparison rather than a relationship.
- **What else the report breaks out.** Sleep, stress and anxiety are compared by platform and by social interaction level on the Recommendations page.

## Data source, date and licence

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

The full record, including what is and is not in the repository, is in [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md).

## Structure and how to run

<p align="center">
  <img src="docs/ARCHITECTURE.svg" alt="Social Pulse architecture: one CSV of 1,200 teens, pandas notebook, SQL Server view, four-page Power BI report and static page" width="100%" />
</p>

The file is a single snapshot with no time dimension, so the report compares groups rather than trends: platform against platform, interaction level against interaction level. Where the data shows no relationship, the page says so instead of drawing a line.
`Python/Python_script.ipynb` cleans `Data/Teen_Mental_Health_Dataset.csv` in pandas and loads it into SQL Server with SQLAlchemy; `SQL/VIEW.sql` creates `vw_SocialMedia_MentalHealth_Analysis` with per-platform counts and averages; `Dashboard/Dashboard.pbix` is the four-page Power BI report (Cover, Overview, Lifestyle, Recommendations); `index.html` renders the web dashboard.

```bash
pip install pandas jupyter sqlalchemy pyodbc
jupyter notebook Python/Python_script.ipynb
```

The full walkthrough, including the data step and any SQL load, is in [`docs/RUNBOOK.md`](docs/RUNBOOK.md).

## Data quality tests

Run of record: a fresh run on 30 December 2026 against `Data/Teen_Mental_Health_Dataset.csv`.

- **Row count** - teens in the file: 1,200
- **Duplicate rows** - exact duplicate rows: 0
- **Missing cells** - nulls anywhere: 0
- **Group counts** - `platform_usage`: Instagram 411, TikTok 398, both 391
- **Means** - the four headline averages: 4.54 h daily use, 6.45 h sleep, stress 5.45, academic performance 2.99
- **Correlation, sleep** - daily hours against sleep hours: r = -0.009
- **Correlation, stress** - daily hours against stress: r = 0.031
- **Correlation, grades** - daily hours against academic performance: r = 0.013
- **Depression flag** - `depression_label`: 3% positive (about 36 records)
- **Scale check** - ordinal fields: stress, anxiety and addiction run 1-10 as self-reported scores with no stated derivation

Every check, with the method and what it does not cover, is in [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md).

## Results and limits

`Data/Teen_Mental_Health_Dataset.csv` holds 1,200 records with no missing values and no duplicate rows, but the repository does not record where it came from or how it was collected: no survey, no sample design, no publisher. The stress, anxiety and addiction columns are ordinal scores whose scale is not defined in the file, and `depression_label` is a binary flag with no stated derivation, so they are compared as they stand rather than treated as clinical measures. The file is a single snapshot with no time dimension, so nothing in it shows change over time or cause and effect. The near-zero correlations between daily use and sleep, stress and academic performance are reported as the absence of a relationship in this file, not as evidence about teenagers in general.



## Dashboard

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/Social-Pulse-Teen-Mental-Health-Analytics/"><img src="Dashboard/Screens/web_overview.png" alt="Social Pulse dashboard, live page: daily usage, sleep, stress and academic performance averages" width="100%" /></a>
</p>
<p align="center">
  <img src="Dashboard/Screens/web_detail.png" alt="Social Pulse dashboard, live page: usage and sleep scatter with a flat line, stress and anxiety by platform, screen time before bed" width="100%" />
</p>
<p align="center"><sub>Screenshots captured from the live page on 30 December 2026, 2400 px wide.</sub></p>

## Reproducing the results

```bash
pip install pandas jupyter sqlalchemy pyodbc
jupyter notebook Python/Python_script.ipynb
```

The full walkthrough, including the data step and the SQL Server load, is in
[`docs/RUNBOOK.md`](docs/RUNBOOK.md).

## Documentation

- [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) - where the data comes from, its period, size and licence.
- [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md) - every check run against the files, with its result.
- [`docs/RUNBOOK.md`](docs/RUNBOOK.md) - setup, data, pipeline, SQL load and dashboard rebuild.

<p align="center">
  <a href="https://almdawyabrahym0-pixel.github.io/Social-Pulse-Teen-Mental-Health-Analytics/"><img src="Dashboard/Screens/Dashboard.png" alt="Social Pulse dashboard: usage, sleep, stress and academic performance by platform" width="100%" /></a>
</p>

- [`docs/DATA_SOURCE.md`](docs/DATA_SOURCE.md) - where the data comes from, its period, size and licence.
- [`docs/DATA_QUALITY_CHECKS.md`](docs/DATA_QUALITY_CHECKS.md) - every check run against the files, with its result.
- [`docs/RUNBOOK.md`](docs/RUNBOOK.md) - setup, data, pipeline, SQL load and dashboard rebuild.
- [`docs/ARCHITECTURE.svg`](docs/ARCHITECTURE.svg) - the pipeline diagram used above.

Run `python scripts/check_repo.py` to re-check the data and the documentation contract; the same script is
ready as a GitHub Actions job in `scripts/ci/checks.yml`.

<p align="center">
  <a href="https://github.com/almdawyabrahym0-pixel/Social-Pulse-Teen-Mental-Health-Analytics"><img src="https://img.shields.io/badge/Repository-121828?style=for-the-badge&logo=github&logoColor=white" alt="Repository" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/Social-Pulse-Teen-Mental-Health-Analytics/"><img src="https://img.shields.io/badge/Live_dashboard-e11d48?style=for-the-badge&logo=githubpages&logoColor=white" alt="Live dashboard" /></a>
  <a href="https://almdawyabrahym0-pixel.github.io/Portfolio/"><img src="https://img.shields.io/badge/Portfolio-0a0d14?style=for-the-badge&logo=googlechrome&logoColor=e11d48" alt="Portfolio" /></a>
</p>

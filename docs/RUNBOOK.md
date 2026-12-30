# Runbook: from nothing to the dashboard

Every command below is written to run from a fresh clone on Windows, macOS or Linux. Where a step
needs the full dataset, it says so.

## 1. Prerequisites

- Python 3.10 or newer with pandas and jupyter.
- Microsoft SQL Server for the view, Power BI Desktop for the report.

## 2. Get the code

```bash
git clone https://github.com/almdawyabrahym0-pixel/Social-Pulse-Teen-Mental-Health-Analytics.git
cd Social-Pulse-Teen-Mental-Health-Analytics
```

## 3. Python environment

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

## 4. Install dependencies

```bash
pip install pandas jupyter sqlalchemy pyodbc
```

## 5. Get the data

Nothing to download: `Data/Teen_Mental_Health_Dataset.csv` ships with the repository.

## 6. Run the pipeline

```bash
jupyter notebook Python/Python_script.ipynb    # cleans the file and loads it into SQL Server
# the dashboard page reads pre-aggregated values in index.html
```

## 7. Load the model (SQL Server, optional)

Run `SQL/VIEW.sql` to create `vw_SocialMedia_MentalHealth_Analysis` with per-platform counts and averages.

## 8. Rebuild the dashboard page

```bash
No build step: `index.html` is a static page with its aggregates embedded.
```

## 9. Open it

- Static page: open `index.html`, or the [published version](https://almdawyabrahym0-pixel.github.io/Social-Pulse-Teen-Mental-Health-Analytics/).
- Power BI: open `Dashboard/Dashboard.pbix` for the four-page report.

## Troubleshooting

- **The notebook cannot connect.** It writes to SQL Server through SQLAlchemy; set your own connection string before running that cell.
- **A chart is blank on the page.** The scatter uses WebGL; a browser with it disabled shows a plotly warning instead.

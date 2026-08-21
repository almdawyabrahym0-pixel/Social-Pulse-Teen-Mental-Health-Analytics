# Social-Pulse-Teen-Mental-Health-Analytics
An end-to-end data analytics project exploring the impact of social media (TikTok, Instagram) on teen mental health, sleep patterns, and academic performance. Built with Python, SQL Server, and Power BI.

# 📊 Social Pulse: Teen Mental Health & Social Media Analytics

An end-to-end data analytics project investigating the correlation between social media usage (TikTok, Instagram), daily habits, and mental health metrics among teenagers.

---

## 🚀 Project Overview
This project processes, stores, models, and visualizes a dataset of **1,200 records** to uncover critical insights regarding screen time, sleep deprivation, stress, and academic performance.

* **Data Cleaning & Exploration:** Performed using Python (Pandas) inside Jupyter Notebooks.
* **Database & Management:** Loaded and structured using SQL Server via SQLAlchemy.
* **Business Intelligence:** Visualized with an interactive, multi-page Power BI dashboard.

---

## 🛠️ Tech Stack & Tools
* **Python:** Pandas, SQLAlchemy, PyODBC (Data Preprocessing & ETL)
* **SQL Server:** Database creation, views, and aggregations
* **Power BI:** Interactive Dashboard & Data Visualization

---

## 📈 Key Insights & Dashboard Pages
The Power BI report consists of 4 main interactive pages:
1. **Overview:** High-level metrics tracking total users (1,200), average daily usage (4.54 hours), sleep hours, and stress indices.
2. **Lifestyle:** Examines how screen time before sleep interferes with academic performance and sleep hours across platforms.
3. **Recommendations:** Highlights the protective role of social interaction levels and tracks demographic distributions.
4. **Cover:** Professional project branding and navigation.

---

## ⚙️ Workflow & Code Snippets

## 1. Data Cleaning & Validation (Python)
python
import pandas as pd

# Load dataset
df = pd.read_csv('Teen_Mental_Health_Dataset.csv')

# Check basic info and null values
print(df.info())
print(df.isnull().sum())
2. Database Migration (SQLAlchemy)
Python
from sqlalchemy import create_engine

server = 'HEMA'
database = 'TEST'
connection_string = f'mssql+pyodbc://@{server}/{database}?driver=ODBC+Driver+17+for+SQLServer&trusted_connection=yes'
engine = create_engine(connection_string)

df.to_sql('Teen_Mental_Health', con=engine, if_exists='replace', index=False)
3. SQL View Creation
SQL
CREATE VIEW vw_SocialMedia_MentalHealth_Analysis AS
SELECT 
    platform_usage,
    COUNT(*) AS total_user_count,
    ROUND(AVG(daily_social_media_hours), 2) AS avg_daily_usage,
    ROUND(AVG(stress_level), 2) AS avg_stress_level,
    ROUND(AVG(sleep_hours), 2) AS avg_sleep_hours
FROM Teen_Mental_Health
GROUP BY platform_usage;
👨‍💻 Author
Ibrahim Al-Maadawi

Data Analyst & Business Intelligence Enthusiast

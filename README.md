# Learner Demographics and Course Enrollment Behavior Analysis – EduPro

An end-to-end data analytics project exploring learner demographics and online course enrollment patterns using Python, Pandas, NumPy, and an interactive Streamlit dashboard.

## Project Overview

This project analyzes learner demographics and course enrollment behavior on the EduPro online learning platform. The goal is to understand who the learners are, which course categories attract the most enrollments, and how enrollment patterns vary across age groups, gender, course types, and course levels.

The analysis combines data cleaning, exploratory data analysis (EDA), visualization, and interactive dashboard development to turn raw enrollment records into meaningful insights for educational stakeholders.

## Project Objectives

- Analyze learner age and gender distribution.
- Understand enrollment patterns across different age groups.
- Explore gender-based differences in course-level preferences.
- Identify popular course categories.
- Compare free and paid course enrollments.
- Examine monthly enrollment trends.
- Present findings through an interactive dashboard.

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Data analysis |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib & Seaborn | Exploratory data visualization |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| Jupyter Notebook / Google Colab | Analysis environment |
| GitHub | Project documentation and version control |

## Dataset Overview

The project uses an anonymized dataset containing:

- **10,000** enrollment transactions
- **3,000** unique learners
- **60** courses
- **60** teachers
- **12** course categories
- Transaction records covering January–December 2025

The public dataset has been anonymized. Personal names and email addresses have been excluded, and learner IDs have been pseudonymized.

## Key Performance Indicators

| KPI | Result |
|---|---:|
| Total Enrollments | 10,000 |
| Unique Learners | 3,000 |
| Average Enrollments per Learner | 3.33 |
| Free Course Enrollment Share | 64.03% |
| Paid Course Enrollment Share | 35.97% |
| Female Learner Participation | 50.67% |
| Male Learner Participation | 49.33% |
| Top Course Category | Data Science |
| Data Science Enrollments | 916 |
| Most Popular Course Level | Beginner |
| Beginner Enrollments | 3,573 |

## Key Analytical Findings

- Learners aged 26–35 represent the largest age group, accounting for 48.20% of unique learners.
- Female learners account for 50.67% of the learner population, while male learners account for 49.33%.
- Data Science is the most enrolled course category, with 916 recorded enrollments.
- Beginner-level courses have the highest enrollment count, with 3,573 transactions.
- Free courses account for 64.03% of all recorded enrollment transactions.
- June recorded the highest monthly enrollment count, while October recorded the lowest.

## Interactive Dashboard
🚀 **Live Dashboard:** [Explore EduPro Learner Analytics](https://unnati-lohakare-edupro-learner-analytics-dashboardapp-impmgm.streamlit.app/)

Explore learner demographics, course enrollment patterns, interactive charts, and key performance indicators through the live Streamlit application.

The Streamlit dashboard provides an interactive view of learner and enrollment patterns.

### Dashboard Features

- KPI cards for key enrollment metrics.
- Gender participation analysis.
- Free versus paid enrollment comparison.
- Age-group enrollment analysis.
- Course category popularity.
- Course-level preference analysis.
- Monthly enrollment trends.
- Learner enrollment concentration.
- Interactive sidebar filters for age group, gender, course category, and course level.
- Dynamic business insights.
- Filtered dataset download.
- Reset All Filters functionality.

### Dashboard Screenshots

### Dashboard Preview

![Learner Participation by Gender](visuals/dashboard_chart_1.png)
![Free vs Paid Course Enrollments](visuals/dashboard_chart_2.png)
![Learner Demographics Analysis & Course Category Analysis](visuals/dashboard_chart_3_&_4.png)
![Course Level Analysis](visuals/dashboard_chart_5.png)
![Enrollment Trends and Learner Engagement](visuals/dashboard_chart_6.png)
![Learner Enrollment Concentration](visuals/dashboard_chart_7.png)

Explore the dashboard screenshots in the [visuals folder](visuals/).

## Repository Structure

```text
EduPro-Learner-Analytics/
│
├── dashboard/
│   ├── README.md
│   ├── app.py
│
├── data/
│   ├── EduPro_KPI_Summary.csv
    ├── EduPro_Merged_Data_Public.csv
│   └── README.md
│
├── notebooks/
│   ├── EduPro_Learner_Analytics_EDA.ipynb
│   └── README.md
│
├── reports/
│   ├── EduPro_Research_Paper_and_Executive_Summary.docx
│   ├── EduPro_Research_Paper_and_Executive_Summary.pdf
│   └── README.md
│
├── visuals/
│   ├── README.md
│   ├── dashboard_chart_1.png
|   ├── dashboard_chart_2.png
|   ├── dashboard_chart_3_&_4.png
|   ├── dashboard_chart_5.png
|   ├── dashboard_chart_6.png
|   └── dashboard_chart_7.png
│
├── .gitignore
├── README.md
└── requirements.txt
```

## How to Run the Dashboard Locally

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd EduPro-Learner-Analytics
```

Replace `YOUR_REPOSITORY_URL` with your actual GitHub repository URL.

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit application

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your default browser.

## Project Documentation

- [Exploratory Data Analysis Notebook](notebooks/EduPro_Learner_Analytics_EDA.ipynb)
- [Public Dataset](data/EduPro_Merged_Data_Public.csv)
- [KPI Summary](data/EduPro_KPI_Summary.csv)
- [Research Paper – PDF](reports/EduPro_Research_Paper_and_Executive_Summary.pdf)
- [Research Paper – Word](reports/EduPro_Research_Paper_and_Executive_Summary.docx)
- [Dashboard Screenshots](visuals/)

## Limitations

- The analysis covers only the available January–December 2025 records.
- Learner ages range from 15 to 35 in the dataset.
- Enrollment transactions represent recorded enrollments, not course completions.
- The analysis is descriptive and does not establish causation or predict future behavior.
- Enrollment counts alone cannot explain learners' motivations or preferences.

## Privacy and Data Disclaimer

The public dataset is anonymized for portfolio demonstration purposes. Personal names and email addresses have been excluded, and learner identifiers have been pseudonymized. The original source workbook is not included in this repository.

## Conclusion

This project demonstrates an end-to-end data analytics workflow, from data preparation and exploratory analysis to interactive dashboard development and research reporting.

It highlights how structured data analysis and visualization can help educational stakeholders understand learner demographics and enrollment behavior.

---

**Developed as a Data Analytics Portfolio Project**

**Skills:** Python | SQL-ready analytical thinking | Pandas | NumPy | EDA | Data Visualization | Streamlit | Power BI-style Dashboard Design

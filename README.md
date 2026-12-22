# IRF Suppression Risk Analytics
### End-to-End CMS Inpatient Rehabilitation Facility Quality Pipeline
**PostgreSQL → Excel → Power BI → Python → Tableau**

[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white)](https://github.com/sakurakonami/Hospital-Rehab-Analysis)
[![Excel](https://img.shields.io/badge/Excel-217346?style=flat&logo=microsoft-excel&logoColor=white)](https://github.com/sakurakonami/IRF-Quality-Benchmarking)
[![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=flat&logo=power-bi&logoColor=black)](https://github.com/sakurakonami/IRF-Quality-Benchmarking-P3-Power-BI-)
[![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)](https://github.com/sakurakonami/IRF-Quality-Benchmark-P4-Python-P5-Tableau)
[![Tableau](https://img.shields.io/badge/Tableau-E97627?style=flat&logo=tableau&logoColor=white)](https://github.com/sakurakonami/IRF-Quality-Benchmark-P4-Python-P5-Tableau)

---

## Quick Links to Each Project

| Part | Project | Repository |
|------|---------|------------|
|  **Part 1** | Hospital Rehab Analysis (PostgreSQL and SQL) | [View Repo →](https://github.com/sakurakonami/Hospital-Rehab-Analysis) |
| **Part 2** | IRF Quality Benchmarking (Excel) | [View Repo →](https://github.com/sakurakonami/IRF-Quality-Benchmarking) |
| **Part 3** | IRF Quality Benchmarking (Power BI) | [View Repo →](https://github.com/sakurakonami/IRF-Quality-Benchmarking-P3-Power-BI-) |
| **Parts 4 & 5** | IRF Quality Benchmarking (Python + Tableau) | [View Repo →](https://github.com/sakurakonami/IRF-Quality-Benchmark-P4-Python-P5-Tableau) |

---

## Business Problem

A national post-acute care network must decide which Inpatient Rehabilitation Facilities (IRFs) to include in its preferred referral network. Three obstacles block that decision:

1. **Incomparable measures** — CMS quality data spans four measures (pressure ulcer SIR, falls with major injury SIR, discharge-to-community rate, potentially preventable readmission rate) on different scales and directions.
2. **Systematic suppression** — **78.7% of facilities (962 of 1,222)** are suppressed on at least one measure, so most facilities cannot be fully benchmarked.
3. **No governed workflow** — analysis lives in manual spreadsheets with no audit trail, no refresh governance, and no way to trace a recommendation back to its source data.

**Core question:** Which facilities are safe to steer referrals to — and how much does CMS data suppression limit that answer?

---

## Solution Architecture


## Part 1 — PostgreSQL ETL & Dimensional Modeling
**Repository:** [Hospital-Rehab-Analysis](https://github.com/sakurakonami/Hospital-Rehab-Analysis)
![](/04_sql_pipeline/Images/GPT%20Image%20Flow.png)

### What I Built
A reproducible ETL pipeline transforming raw CMS data (long format, inconsistent scoring types) into a provider-level quality scorecard and benchmarking views.

### Technical Highlights
- **Data profiling** — identified leading-zero issues in CCN and ZIP codes (VARCHAR vs. integer), staged mixed-type fields (numeric scores, text benchmarks, suppressed footnotes) as TEXT to prevent import failures.
- **Semantic layer** — engineered a `measure_reference` data dictionary mapping cryptic CMS codes (e.g., `I_006_01_SIR`) to human-readable measure families and "direction of good" (higher vs. lower is better).
- **Advanced SQL** — CTEs, window functions, pivoting, views, `CORR()` for co-performance analysis.
- **Composite index** — converted benchmark categories to a +1 / 0 / -1 scale with sensitivity analysis across weighting schemes.
![](/04_sql_pipeline/Images/Data%20Ingestion%20&%20ETL%20Phase%201.png)
### Key Findings
- **Quality is measure-specific** — facilities that excel in discharge-to-community do not necessarily excel in readmissions. A single "quality score" cannot substitute for granular, measure-level evaluation in referral decisions.
- **Suppression is systematic** — concentrated in low-volume and specialty facilities; missing data biases national and state averages toward larger, established facilities.
- **Only 21.3% (260 of 1,222) of facilities are fully benchmarkable** across all four measures. The composite index serves only as a screening tool; final network decisions must rely on the measure-level scorecard.

### SQL Pipeline Structure
| Script | Purpose |
|--------|---------|
| `01_create_table.sql` | Staging table + `measure_reference` dictionary |
| `02_cleaning_tables.sql` | Drop non-analytical columns, optimize performance |
| `03_scorecards_and_views.sql` | Pivot to provider scorecard, geographic roll-ups, co-performance, suppression bias |
| `04_composite_index.sql` | Weighted composite indicator, top/bottom rankings, coverage statement |


---

## Part 2 — Excel Dashboard & Suppression Audit
**Repository:** [IRF-Quality-Benchmarking](https://github.com/sakurakonami/IRF-Quality-Benchmarking)

![](/03_quality_benchmarking/Images/Dashboard.png)

### What I Built
A single-screen Excel dashboard with leaderboard, suppression audit, geographic view, and measure-independence analysis.

### Technical Highlights
- **Data modeling** — joined three tables (`irf_composite_index`, `irf_facility_scorecard`, `measure_reference`) on `ccn` and `measure_code`.
- **Excel analytics functions** — LET, FILTER, SORTBY, TAKE, HSTACK, COUNTIFS, AVERAGEIFS, IFERROR, XLOOKUP.
- **Diagnosed a `#DIV/0!` error** — confirmed `COUNTA` returned 1,222 (data present) while `COUNT` returned 0 (text-stored numbers), solved with `LET + VALUE + FILTER + ISNUMBER`.
- **Referral-safety framework** — translated CMS measures into Safe / Caution / Cannot judge decision categories.
![](/03_quality_benchmarking/Images/Better%20Vs%20Worse%20Benchmark%20Sates.png)
### Key Findings
- **Roughly 85–90% of IRFs are Partial/suppressed** — CMS hides at least one measure, so they cannot be ranked or compared.
- **Only a small, fully-measured minority qualifies as genuinely safe to steer referrals to** — fully benchmarkable with no "worse than national benchmark" verdict.
- **Suppression is presented as a first-class KPI**, not a footnote — decision-makers see both the recommendation and its confidence level.
![](/03_quality_benchmarking/Images/IRF_Facility_scorecard.png)


---

## Part 3 — Power BI Governed Referral Tool
**Repository:** [IRF-Quality-Benchmarking-P3-Power-BI-](https://github.com/sakurakonami/IRF-Quality-Benchmarking-P3-Power-BI-)
![](/02_bi_dashboards/Images/Final%20Dashboard.png)

### What I Built
A governed, auditable BI solution answering the referral question with filterable drill-down, KPI cards, and a printable audit report.

### Technical Highlights
- **Star-schema data modeling** — relationships on `ccn`, `state`, `city`, `cms_region`; data categories set for map rendering.
- **DAX measures** — `CALCULATE`, `COUNTROWS`, `SWITCH`, `ISBLANK`, `DIVIDE`; calculated columns for composite meaning and negative score count.
- **Eligibility rule validation** — mismatch check (`measures_evaluable = 4` vs. `benchmark_status = "Fully benchmarkable"`) returned **0 mismatches across 1,222 facilities**.
- **Audit report page** — vertical document layout with provider name, composite score, negative score count, referral-ready count, CMS region, coverage %, and timestamp; bookmark navigation preserves active slicer selections.
- **Clear Filters button** — one-click reset, cutting roughly two minutes off each session.
![](/02_bi_dashboards/Images/Filtered%20FL%20result%20Reports.png)
### Key Findings
- **Of 1,222 facilities, only 219 are fully measured and at or above benchmark** — the referral coverage.
- **78.7% suppression rate is the central constraint** on how many facilities the network can confidently recommend — surfaced alongside every recommendation.
- **Region 6** shows the highest share of negative falls, infection, and readmission scores; **Region 1** the lowest.
![](/02_bi_dashboards/Images/FL%20Dash.png)
### Dashboard Components
| Component | Description |
|-----------|-------------|
| KPI cards | Above / at / below benchmark; referral-ready count; coverage % |
| Slicers | State, CMS region, city, benchmark status, composite outcome |
| Donut chart | Benchmark status mix (fully benchmarkable vs. partial/suppressed) |
| Column chart | Distribution by composite score (~110 at benchmark) |
| Pie chart | Negative outcome share by CMS region |
| Filled map | States colored by benchmark position with facility counts |
| Facility table | Full interactive list with benchmark score, composite score, location |


---

## Parts 4 & 5 — Python Predictive Model + Tableau
**Repository:** [IRF-Quality-Benchmark-P4-Python-P5-Tableau](https://github.com/sakurakonami/IRF-Quality-Benchmark-P4-Python-P5-Tableau)
![](/01_predictive_modeling/Images/Dashboard%20Tableau.png)

### What I Built
A predictive pipeline identifying facilities at risk of CMS quality-measure suppression — a payment-reduction and referral-pool risk — paired with an interactive Tableau dashboard for outreach prioritization.

### Technical Highlights
- **Target definition** — `high_risk = 1` when a facility has ≥2 negative scores (proxy for suppression risk; 8 of 260 facilities qualify).
- **Features** — four raw performance measures: pressure ulcer SIR, falls SIR, discharge-to-community rate, potentially preventable readmission rate.
- **Models** — Logistic Regression (baseline) and Random Forest (final); holdout AUC and 5-fold cross-validated AUC.
- **Explainability** — SHAP summary plot translating model output into facility-level risk drivers.
- **Deliverables** — `src/features.py`, `src/train.py`, `src/predict.py`, `outputs/facility_risk_scores.csv`, `outputs/model.pkl`, `outputs/model_report.txt`, plus feature-engineering and explainability notebooks.

### Tableau Dashboard
Answers three questions for every facility:
1. **Who is at risk?** — risk probability and tier
2. **Why are they at risk?** — measure families and benchmark flags driving the score
3. **What should we do?** — recommended outreach action per facility
![](/01_predictive_modeling/Images/Snap%201.png)

---

## Key Findings Across the Pipeline

| Finding | Evidence |
|---------|----------|
| **Suppression is the dominant constraint** | 78.7% of facilities (962/1,222) suppressed on ≥1 measure |
| **Quality is measure-specific** | Co-performance matrix + `CORR()` — high discharge-to-community does not predict low readmissions |
| **Only a small minority is referral-safe** | 219 of 1,222 fully measured and at/above benchmark |
| **Suppression biases averages** | Low-volume and specialty facilities systematically suppressed; national averages skew toward larger facilities |
| **Composite rankings are unstable** | Sensitivity analysis shows rankings shift under different weighting schemes; only 21.3% fully benchmarkable |
| **Risk can be predicted** | Random Forest with 5-fold CV + AUC; SHAP identifies top drivers for targeted outreach |

---

## Skills Demonstrated

**Data Engineering:** ETL · PostgreSQL · DDL/DML · Data Profiling · Data Cleaning · Data Type Mapping · Dimensional Modeling · Star-Schema · Advanced SQL (CTEs, Window Functions, Views, Pivoting) · Git/GitHub

**Analytics & Modeling:** Statistical Analysis · Correlation Analysis · Composite Scoring · Sensitivity Analysis · Logistic Regression · Random Forest · 5-Fold Cross-Validation · AUC Evaluation · SHAP Explainability · Feature Engineering

**Business Intelligence:** Excel (PivotTables, LET/FILTER/SORTBY, XLOOKUP, slicers) · Power BI (DAX, Power Query, bookmarks, action buttons) · Tableau · Dashboard Design · KPI Development · Audit Reporting

**Healthcare Domain:** CMS IRF Quality Measures · SIR · Risk-Standardized Rates · Benchmark Status Interpretation · Data Suppression · Referral-Network Decision Support · HIPAA Compliance

---

## Author

**Tabitha Harr** — Bilingual (English/Spanish) Healthcare Data Analyst
Bachelor of Science, Software Engineering · Certified Occupational Therapy Assistant (COTA/L)

[LinkedIn](www.linkedin.com/in/tabitha-harr) · [GitHub](https://github.com/sakurakonami) · [Email](mailto:Tabith3@live.com)

---

*This project demonstrates the full analyst workflow — from raw CMS data to governed dashboard to predictive modeling — with data suppression treated as a first-class finding rather than an inconvenience.*
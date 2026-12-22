# IRF Quality Benchmarking & Suppression Risk Predictor
A healthcare analytics project that predicts which Inpatient Rehabilitation Facilities (IRFs) are at risk of CMS quality-measure suppression, so a referral network can prioritize outreach and protect its referral pool.

![](/Images/Dashboard%20Tableau.png) 
Tableau Dashboard answers: which facilities are highest risk, why, and what outreach tier they should receive.

## Business Problem
Inpatient Rehabilitation Facilities must report 4/4 quality measures to CMS. Facilities that fall below reporting thresholds risk payment reductions and can drop out of a complete referral pool. Network operations teams need to know which facilities are at highest risk before the next reporting cycle so outreach can be targeted, not random.

This project answers three questions:

* Who is at risk? — a risk probability and tier for every facility

* Why are they at risk? — the measure families and benchmark flags driving the score

* What should we do? — a recommended outreach action per facility

## Entire Project: 
[Part 1: PostgreSQL](https://github.com/sakurakonami/Hospital-Rehab-Analysis.git) 

[Part 2: MS Excel](https://github.com/sakurakonami/IRF-Quality-Benchmarking.git)

[Part 3: MS Power BI](https://github.com/sakurakonami/IRF-Quality-Benchmarking-P3-Power-BI-.git)

[Part 4: Jupyter Notebook Python & Pandas](https://github.com/sakurakonami/IRF-Quality-Benchmarking-P4-Python-.git)

[Full Google Document of Process](https://docs.google.com/document/d/e/2PACX-1vQemEsrcNvl8dz09Qtlb53hul2_BqjvXjNxms6_SyoENHA1IduBtA6ZdTsbpG9YBrxQVT5SQBcJQvGI/pub)

[Part 5: Tableau](https://public.tableau.com/app/profile/tabitha.harr1183/viz/IRFP5/IRFPredicabilityDashboard?publish=yes)

## Tools Used
* Python Pandas, NumPy, Matplotlib, Jupyter Notebook, VS Code, SHAP, Scikit-learn
* Tableau Desktop, Tableau Public
* GitHub, Git, Excel, PowerBI

## Data
Three CMS tables (single snapshot):
- `raw/measure_reference.csv` — measure metadata
- `raw/irf_facility_scorecard.csv` — raw facility-level measure values
- `raw/irf_composite_index.csv` — derived composite scores and benchmark status

260 facilities across 10 CMS regions.
![](/Images/Raw%20Data.png)

## Methodology
- **Target:** `high_risk = 1` when a facility has ≥2 negative scores (proxy for
  suppression risk; 8 of 260 facilities qualify).
- **Features used:** four raw performance measures — pressure ulcer SIR, falls SIR,
  discharge-to-community rate, potentially preventable readmission rate.
- **Models:** Logistic Regression (baseline) and Random Forest (final).
- **Evaluation:** holdout AUC and 5-fold cross-validated AUC.
- **Explainability:** SHAP summary plot.![](/Images/Snap%201.png)![](/Images/Snap2.png)


## Deliverables
- `src/features.py` :Feature engineering module
- `src/train.py`: Model training + evaluation
- `src/predict.py`: Scoring + risk tier + outreach recommendation
- `outputs/facility_risk_scores.csv` — per-facility risk probability, tier, driver,
- `notebooks/02_feature_engineering.ipynb`: 	Feature engineering walkthrough
- `notebooks/04_explainability.ipynb` : SHAP analysis ![](/Images/04.png)
- `outputs/model.pkl` : Trained model artifact
- `outputs/model_report.txt`: AUC and classification metrics


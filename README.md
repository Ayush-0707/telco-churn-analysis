# Telco Customer Churn Analysis

End-to-end analysis of **7,043** telecom customer records using Python, SQL, Excel, and Tableau Public to identify high-churn segments and prioritise retention outreach.

## Business Problem
1. What is the overall customer churn rate?
2. Which customer segments leave most often?
3. Which 100 high-risk customers should the retention team contact first?

## Dashboard Preview
![Telco Customer Churn Dashboard](dashboard/churn_dashboard.png)

- **Live Interactive Dashboard:** [View on Tableau Public](https://public.tableau.com/views/Telco_churndashboard/ChurnDashboard?:language=en-US&publish=yes)

---

## Key Findings (Verified Across Python, SQL & Excel)
- **Overall Churn Rate:** **26.5%** (1,869 of 7,043 customers), confirmed identically in Python, SQLite (`queries.sql`), Excel pivot (`outputs/churn_pivot.xlsx`), and Tableau.

| Segment | Highest-Risk Group | Lowest-Risk Group | Takeaway |
|---|---|---|---|
| **Contract Type** | Month-to-month (**42.7%**) | Two-year (**2.8%**) | Short-term contracts churn 15x more often than two-year plans |
| **Tenure** | 0–12 months (**47.4%**) | 49–72 months (**9.5%**) | Nearly half of new customers leave within their first year |
| **Internet Service** | Fiber optic (**41.9%**) | No internet (**7.4%**) | Fiber optic users show the highest churn among service tiers |
| **Payment Method** | Electronic check (**45.3%**) | Credit card auto (**15.2%**) | Manual electronic-check payers churn 3x more than auto-pay users |
| **Monthly Charges** | Churned avg: **$74.44** | Retained avg: **$61.27** | Higher monthly bills correlate with higher customer exit |

---

## Predictive Model Summary
Trained a class-balanced **Logistic Regression** model on an 80/20 stratified train-test split and benchmarked it against a **Random Forest** baseline:

| Model | ROC-AUC | Churner Recall | Churner Precision | Why Chosen |
|---|---|---|---|---|
| **Logistic Regression** | **0.842** | **0.78** (293 / 374 caught) | **0.50** | Higher ROC-AUC and clear feature weights |
| **Random Forest** | 0.824 | — | — | Benchmark comparison |

- **Data Cleaning:** Converted `TotalCharges` to numeric and filled 11 blank rows (`0` tenure) with `0` instead of dropping data; removed `customerID` to prevent ID leakage.

---

## Recommended Retention Action
- **Target List:** Exported the top 100 highest-risk test customers in `outputs/high_risk_customers.csv` (churn probabilities up to **93.8%**, mostly month-to-month accounts paying **$83–$106/month**).
- **ROI Check:** Using an illustrative **$15/month** discount *(assumption)* against the **$74.44/month** churned average bill, the offer breaks even and turns profitable once a retained customer stays for at least **2 additional months** *(assumption)*.

---

## Project Structure
- `churn_analysis.ipynb` — Data cleaning, EDA charts, Logistic Regression vs Random Forest, and top 100 high-risk export
- `make_db.py` & `queries.sql` — SQLite database builder (`data/telco.db`) and SQL cross-check queries
- `dashboard/churn_dashboard.png` — Exported Tableau Public dashboard visual
- `outputs/` — Saved charts, `telco_clean.csv`, `high_risk_customers.csv`, and `churn_pivot.xlsx`
- `requirements.txt` — Python dependencies

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Download `WA_Fn-UseC_-Telco-Customer-Churn.csv` from Kaggle into `data/`
3. Run `churn_analysis.ipynb` top-to-bottom, then run `python make_db.py`

## Limitations
- Static historical snapshot; measuring actual retention lift requires an A/B campaign test.
- Segment differences show correlation in historical data rather than proven causation.
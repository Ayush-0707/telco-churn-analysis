# Telco Customer Churn Analysis

Analysis of telecom customer churn (7,043 rows, 21 columns) using Python, SQL, and Power BI to see which customer segments leave most often and how retention outreach can be prioritised.

## Business Problem
Keeping existing customers is usually more cost-effective than acquiring new ones. This project focuses on three practical questions:
1. What is the overall churn rate?
2. Which customer segments have higher churn?
3. Who is in the top 100 highest-risk group, and when does a retention offer make financial sense?

## Data & Cleaning
- **Dataset:** Telco Customer Churn dataset (7,043 rows, 21 columns). Raw data (`data/`) is excluded from GitHub via `.gitignore`.
- **Cleaning choices:**
  - Converted `TotalCharges` to numeric and filled blank values (`11` rows, corresponding to `0` tenure) with `0` instead of dropping rows.
  - Mapped `Churn` (`Yes` -> `1`, `No` -> `0`) so churn rates can be computed as averages and used in classification models.
  - Dropped `customerID` before model training because an identifier carries no predictive signal.

## Key Findings (Python & SQL Cross-Check)
- **Monthly charges:** Churned customers had a higher average monthly charge (**$74.44**) than retained customers (**$61.27**).
- **Payment method:** Electronic check users churned at **45.3%**, compared to **15.2%** for automatic credit card and **16.7%** for automatic bank transfer.
- **Internet service:** Fiber optic users churned at **41.9%**, compared to **19.0%** for DSL and **7.4%** for customers without internet service.
- **Contract type:** Month-to-month customers churned at **42.7%**, compared to **11.3%** for one-year and **2.8%** for two-year contracts.
- **SQL & Python check:** Cross-checked core metrics in SQLite (`make_db.py` and `queries.sql`) against Python results so the numbers stay consistent across tools.

## Baseline Model Results
Evaluated a class-balanced **Logistic Regression** model on the held-out test set and compared it against a **Random Forest** baseline:
- **Logistic Regression ROC-AUC:** `0.842`
- **Churner recall:** `0.78` (caught 293 out of 374 churned customers in the test set)
- **Churner precision:** `0.50`
- **Random Forest ROC-AUC:** `0.824` (Logistic Regression had a slightly higher ROC-AUC and is easier to interpret via feature weights)

## Business Recommendation & ROI Logic
Send a targeted retention offer to the top 100 high-risk customers exported in `outputs/high_risk_customers.csv`. If the retention offer costs **X** *(assumption)* and a customer's monthly value is **Y** *(assumption)*, the offer is profitable when retention keeps the customer active long enough that the net retained revenue exceeds the offer cost (for example, at an illustrative **$15/month** offer cost *(assumption)* and **~$74/month** churned average bill *(assumption)*, keeping a customer for at least **2 additional months** *(assumption)* retains more net revenue than the offer costs).

## Project Files
| File / Folder | Purpose |
|---|---|
| `churn_analysis.ipynb` | Data cleaning, EDA, charts, Logistic Regression vs Random Forest, and top 100 high-risk export |
| `make_db.py` & `queries.sql` | Builds `data/telco.db` and runs SQL cross-check queries |
| `outputs/high_risk_customers.csv` | Top 100 high-risk test customers ranked by predicted churn probability |
| `outputs/` | Saved charts and analysis outputs |
| `requirements.txt` | Python libraries required to run the project |

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Place `WA_Fn-UseC_-Telco-Customer-Churn.csv` inside `data/`
3. Run `churn_analysis.ipynb` in VS Code or Jupyter, then run `python make_db.py`

## Current Status & Next Steps
- [x] Data cleaning, EDA, and cross-checks
- [x] Baseline Logistic Regression vs Random Forest comparison
- [x] Feature importance and top 100 high-risk customer export (`outputs/high_risk_customers.csv`)
- [ ] Save all verified SQL queries in `queries.sql` and push updates to GitHub
- [ ] Export `outputs/telco_clean.csv` and build the Power BI dashboard

## Limitations
- Based on a static historical snapshot; measuring real retention lift requires controlled testing or campaign tracking.
- Observed differences across segments show association in the data, not proven causation.
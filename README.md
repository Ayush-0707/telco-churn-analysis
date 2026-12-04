# Telco Customer Churn Analysis

Analysing which telecom customers are likely to leave (churn) and what they have in common, using Python, SQL and Power BI.

**Status:** 🚧 In progress

## Business question
Which customers are leaving, and what can the company do to keep them?

## Early EDA findings (in progress)
- **Monthly charges:** Churned customers had a higher average monthly charge (**74.44**) compared to retained customers (**61.27**).
- **Payment method:** Electronic check users showed a **45.3%** churn rate, compared to **15.2%** for automatic credit card and **16.7%** for automatic bank transfer.
- **Internet service:** Fiber optic users showed a **41.9%** churn rate, compared to **19.0%** for DSL and **7.4%** for customers without internet service.

## Baseline model results
Evaluated a class-balanced **Logistic Regression** model on the held-out test set and compared it against a **Random Forest** baseline:
- **Logistic Regression ROC-AUC:** `0.842`
- **Churner recall:** `0.78` (caught 293 out of 374 churned customers in the test set)
- **Churner precision:** `0.50`
- **Random Forest ROC-AUC:** `0.824` (Logistic Regression performed slightly better on ROC-AUC and is easier to interpret)

## Tools
Python (pandas, scikit-learn, Jupyter), SQL, Power BI

## Files in this repo
| File | What it is |
|---|---|
| `churn_analysis.ipynb` | Main analysis notebook (cleaning, EDA, and baseline churn models) |
| `outputs/` | Charts and results saved from the notebook |
| `requirements.txt` | Python libraries needed |

## How to run
1. `pip install -r requirements.txt`
2. Open `churn_analysis.ipynb` in VS Code or Jupyter and run all cells

## Next steps
- [x] Start EDA and check key churn patterns
- [x] Build and evaluate baseline Logistic Regression model
- [ ] Inspect feature importance and generate top high-risk customer list
- [ ] Add SQL queries and cross-check results
- [ ] Build Power BI dashboard and finalize key findings
# Telco Customer Churn Analysis

# End-to-End Customer Churn Analytics & AI Reporting Suite

An end-to-end data analytics portfolio built on **7,043** telecom customer records combining **Python, SQL, Excel, Tableau Public, and the Gemini API** across three connected workflows:
1. **Project A — Churn EDA & Predictive Modelling (`churn_analysis.ipynb`, `queries.sql`):** Root-cause segmentation, multi-tool KPI verification, and churn risk scoring.
2. **Project B — Automated Weekly KPI Report (`auto_report.py`):** Programmatic KPI extraction with LLM narrative generation and automated number verification.
3. **Project C — Ask-Your-Data Text-to-SQL (`ask_data.py`):** Natural-language querying over SQLite with read-only database enforcement and query guardrails.

---

## Dashboard Preview
![Telco Customer Churn Dashboard](dashboard/churn_dashboard.png)

- **Live Interactive Dashboard:** [View on Tableau Public](https://public.tableau.com/views/Telco_churndashboard/ChurnDashboard?:language=en-US&publish=yes)

---

## Project A: Key Findings (Verified Across Python, SQL, Excel & Tableau)
- **Overall Churn Rate:** **26.5%** (1,869 of 7,043 customers), verified identically across Python, SQLite (`queries.sql`), Excel pivot (`outputs/churn_pivot.xlsx`), and Tableau.

| Segment | Highest-Risk Group | Lowest-Risk Group | Takeaway |
|---|---|---|---|
| **Contract Type** | Month-to-month (**42.7%**) | Two-year (**2.8%**) | Month-to-month plans churn 15x more often than two-year contracts |
| **Tenure** | 0–12 months (**47.4%**) | 49–72 months (**9.5%**) | Nearly half of new customers exit within their first year |
| **Internet Service** | Fiber optic (**41.9%**) | No internet (**7.4%**) | Fiber optic customers show the highest churn among service tiers |
| **Payment Method** | Electronic check (**45.3%**) | Credit card auto (**15.2%**) | Electronic-check payers churn 3x more than auto-pay users |
| **Monthly Charges** | Churned avg: **$74.44** | Retained avg: **$61.27** | Higher monthly charges correlate with higher churn |

### Predictive Model & Retention Action
- **Data Cleaning:** Converted `TotalCharges` to numeric and filled 11 blank rows (`0` tenure) with `0` to preserve new-customer records; dropped `customerID` to prevent ID leakage.
- **Model Comparison (80/20 Stratified Split):**

| Model | ROC-AUC | Churner Recall | Churner Precision | Notes |
|---|---|---|---|---|
| **Logistic Regression** | **0.842** | **0.78** (293 / 374 caught) | **0.50** | Selected for higher ROC-AUC and interpretable feature weights |
| **Random Forest** | 0.824 | — | — | Benchmark comparison |

- **Business Action:** Exported the top 100 highest-risk test accounts in `outputs/high_risk_customers.csv` (churn probabilities up to **93.8%**, monthly bills **$83–$106**). Under an illustrative **$15/month** retention offer *(assumption)* against the **$74.44/month** churned average bill, the offer breaks even once a retained customer stays for at least **2 additional months** *(assumption)*.

---

## Project B: AI Auto-Report Generator (`auto_report.py`)
- **Workflow:** `CSV -> Pandas KPI Aggregation -> Gemini Narrative Summary -> Regex Number Check -> outputs/weekly_report.md`
- **Privacy & Accuracy Guardrails:**
  - Only aggregated KPI metrics (never raw customer rows) are sent to the Gemini API.
  - A post-generation verification check compares numbers in the AI summary against the source KPI JSON to flag unverified figures.
  - Can be scheduled to run automatically every Monday morning via Windows Task Scheduler.

---

## Project C: Ask-Your-Data Text-to-SQL (`ask_data.py`)
- **Workflow:** `English Question + Table Schema -> Gemini SQL Generation -> Safety Validation -> Read-Only SQLite Execution`
- **Safety Layers:**
  1. **Schema-only prompt:** Only column names and types (`PRAGMA table_info`) are shared with the LLM, keeping customer rows local.
  2. **Query validation:** Blocks semicolons and non-`SELECT` keywords (`INSERT`, `UPDATE`, `DELETE`, `DROP`, `ALTER`, `PRAGMA`).
  3. **Read-only connection:** Opens `data/telco.db` with `sqlite3` URI `mode=ro` and prints the generated SQL before displaying results.
- **Evaluation:** Tested on a 10-question benchmark covering counts, churn rates, group-by aggregations, and top-N queries (**9/10** on initial pass due to a transient API `503`, **10/10** on retry).

---

## Repository Structure
- `churn_analysis.ipynb` — Data cleaning, EDA visualisations, Logistic Regression vs Random Forest, and top 100 high-risk export
- `make_db.py` & `queries.sql` — SQLite database builder (`data/telco.db`) and SQL verification queries
- `llm.py` & `test_gemini.py` — Shared Gemini / Ollama client wrapper and connectivity check
- `auto_report.py` — Automated weekly KPI report generator with number verification
- `ask_data.py` — Read-only natural-language-to-SQL CLI assistant
- `dashboard/churn_dashboard.png` — Tableau Public dashboard export
- `outputs/` — Saved charts, `telco_clean.csv`, `high_risk_customers.csv`, `churn_pivot.xlsx`, and `weekly_report.md`
- `requirements.txt` — Python dependencies

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Download `WA_Fn-UseC_-Telco-Customer-Churn.csv` from Kaggle into `data/`
3. Add your key in `.env`: `GEMINI_API_KEY=your_key` and `LLM_PROVIDER=gemini`
4. Run `churn_analysis.ipynb`, then build the database and run the scripts:
   ```bash
   python make_db.py
   python auto_report.py
   python ask_data.py

## Limitations
- Historical snapshot data shows correlation rather than causation; retention lift requires an A/B campaign test.
- LLM-generated text and SQL can occasionally contain formatting or logic errors, requiring automated number checks and query review before business use.
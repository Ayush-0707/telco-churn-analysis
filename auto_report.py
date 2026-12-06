import json
import os
import re

import pandas as pd

from llm import call_llm

DATA_FILE = "data/WA_Fn-UseC_-Telco-Customer-Churn.csv"
OUTPUT_FILE = "outputs/weekly_report.md"


def load_clean():
    df = pd.read_csv(DATA_FILE)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)
    df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})
    return df


def build_kpis(df):
    return {
        "total_customers": int(len(df)),
        "churn_rate_pct": round(float(df["Churn"].mean()) * 100, 1),
        "churn_by_contract_pct": (df.groupby("Contract")["Churn"].mean() * 100).round(1).to_dict(),
        "avg_monthly_charges_churned": round(float(df.loc[df["Churn"] == 1, "MonthlyCharges"].mean()), 2),
        "avg_monthly_charges_retained": round(float(df.loc[df["Churn"] == 0, "MonthlyCharges"].mean()), 2),
        "median_tenure_churned_months": float(df.loc[df["Churn"] == 1, "tenure"].median()),
    }


def make_prompt(kpis):
    return (
        "You are a business analyst. Using ONLY the numbers in the JSON below, "
        "write a summary of about 150 words for a non-technical manager: "
        "3 key findings and 2 recommended actions. Do not invent or estimate any number.\n\n"
        + json.dumps(kpis, indent=2)
    )


def flatten(v):
    if isinstance(v, dict):
        for x in v.values():
            yield from flatten(x)
    else:
        yield float(v)


def unverified_numbers(text, kpis):
    allowed = list(flatten(kpis))
    found = [float(n) for n in re.findall(r"\d+(?:\.\d+)?", text)]
    return [n for n in found if not any(abs(n - a) < 0.051 for a in allowed)]


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    df = load_clean()
    kpis = build_kpis(df)
    print("KPIs:", json.dumps(kpis))

    text = call_llm(make_prompt(kpis))
    flagged = unverified_numbers(text, kpis)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("# Weekly Churn Report\n\n" + text)
        if flagged:
            f.write(f"\n\n> Warning: ye numbers KPIs se match nahi hue, manually check karo: {flagged}")

    print(text)
    print("\nReport saved to", OUTPUT_FILE)
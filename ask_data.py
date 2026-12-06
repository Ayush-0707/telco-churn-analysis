import re
import sqlite3
import pandas as pd
from llm import call_llm

DB_FILE = "data/telco.db"


def get_schema() -> str:
    conn = sqlite3.connect(f"file:{DB_FILE}?mode=ro", uri=True)
    try:
        cols = conn.execute("PRAGMA table_info(customers)").fetchall()
    finally:
        conn.close()
    if not cols:
        raise RuntimeError("Table 'customers' not found. Run `python make_db.py` first.")
    return "Table customers(" + ", ".join(f"{c[1]} {c[2]}" for c in cols) + ")"


def clean_sql(text: str) -> str:
    text = re.sub(r"```(?:sql)?", "", text, flags=re.I).strip()
    return text.rstrip(";").strip()


def is_safe_select(sql: str) -> bool:
    if not sql or ";" in sql:
        return False
    if not re.match(r"(?is)^\s*select\b", sql):
        return False
    banned = r"\b(insert|update|delete|drop|alter|create|attach|pragma|replace)\b"
    return not re.search(banned, sql, re.I)


def ask(question: str):
    prompt = (
        "Write ONE SQLite SELECT query that answers the question. "
        "Return only the SQL, no explanation or markdown.\n"
        "Rules:\n"
        "- Always give clean snake_case aliases using AS for every aggregated or calculated column "
        "(e.g., SELECT COUNT(*) AS total_customers, ROUND(AVG(Churn) * 100, 1) AS churn_rate_pct FROM customers).\n"
        "- Round percentages and averages to 1 or 2 decimal places with ROUND().\n"
        "- Churn is 1 if the customer left and 0 if the customer stayed.\n"
        f"Schema: {get_schema()}\n"
        f"Question: {question}"
    )

    try:
        raw_sql = call_llm(prompt)
    except Exception as e:
        print(f"LLM service unavailable right now ({type(e).__name__}). Please try again in a few seconds.")
        return None

    sql = clean_sql(raw_sql)
    print("Generated SQL:", sql)

    if not is_safe_select(sql):
        print("Blocked: only a single SELECT query is allowed.")
        return None

    conn = sqlite3.connect(f"file:{DB_FILE}?mode=ro", uri=True)
    try:
        return pd.read_sql_query(sql, conn)
    except Exception as e:
        print("SQL error:", e)
        return None
    finally:
        conn.close()


if __name__ == "__main__":
    while True:
        q = input("\nAsk a question (type 'exit' to quit): ").strip()
        if not q:
            continue
        if q.lower() == "exit":
            break
        out = ask(q)
        if out is not None:
            print(out.to_string(index=False))
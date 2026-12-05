import sqlite3

import pandas as pd

df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)
df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})

conn = sqlite3.connect("data/telco.db")
df.to_sql("customers", conn, if_exists="replace", index=False)
conn.close()
print("Database created: data/telco.db")



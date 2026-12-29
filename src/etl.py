from pathlib import Path
import pandas as pd
import sqlite3

#PATH TO FILE IN ANY COMPUTER 
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_PATH = BASE_DIR / "data" / "raw" / "online_retail_II.csv"
DB_PATH = BASE_DIR / "data" / "processed" / "retail.db"

df = pd.read_csv(RAW_PATH)
raw_rows = len(df)

#RENAMING COLUMNS TO SQL STANDARTS
df = df.rename(
    columns={
        "Invoice": "invoice",
        "StockCode": "stock_code",
        "Description": "description",
        "Quantity": "quantity",
        "InvoiceDate": "invoice_date",
        "Price": "price",
        "Customer ID": "customer_id",
        "Country": "country",
    }
)
df = df.drop_duplicates().copy()
duplicates_removed = raw_rows - len(df)

#ISO FROMATTING AND REMOVING SPACES
df["invoice"] = df["invoice"].astype(str).str.strip()
df["stock_code"] = df["stock_code"].astype(str).str.strip()
df["description"] = df["description"].str.strip()
df["country"] = df["country"].str.strip()
df["invoice_date"] = pd.to_datetime(df["invoice_date"]).dt.strftime("%Y-%m-%d %H:%M:%S")

#SETTING FLAGS (1 IS TRUE ,0 IS FALSE )
df["is_cancelled"] = df["invoice"].str.startswith("C").astype(int)
df["is_adjustment"] = (df["price"] <= 0).astype(int)
df["line_total"] = (df["quantity"] * df["price"]).round(2)
#SHWOING HOW MANY ARE 1 AND HOW MANY ARE 0
print("Cancelled rows (flag=1):", df["is_cancelled"].sum())
print("Adjustment rows (flag=1):", df["is_adjustment"].sum())

print("Raw rows:", raw_rows)
print("Exact duplicates removed:", duplicates_removed)
print("Rows after dedup:", len(df))

print("Raw rows:", raw_rows)
print("New columns:", df.columns.tolist())


DB_PATH.parent.mkdir(parents=True, exist_ok=True)
with sqlite3.connect(DB_PATH) as conn:
    df.to_sql("transactions", conn, if_exists="replace", index=False)

print("Saved to SQLite:", DB_PATH)
-- Query 1: Overall reconciliation (sales vs cancellations vs adjustments)
SELECT
    CASE
        WHEN is_adjustment = 1 THEN 'adjustment'
        WHEN is_cancelled = 1 THEN 'cancelled'
        ELSE 'regular_sale'
    END AS row_type,
    COUNT(*) AS rows_count,
    ROUND(SUM(line_total), 2) AS total_amount
FROM transactions
GROUP BY row_type
ORDER BY total_amount DESC;
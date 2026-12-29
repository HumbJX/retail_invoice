from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "online_retail_II.csv"

df = pd.read_csv(DATA_PATH)

print("Размер таблицы:", df.shape)
print("Колонки:", df.columns.tolist())
print("\nТипы данных:")
print(df.dtypes)
print("\nПервые 5 строк:")
print(df.head())
print("\nMissing values:")
print(df.isna().sum())

print("\nDuplicate rows:", df.duplicated().sum())

cancellations = df["Invoice"].astype(str).str.startswith("C").sum()
print("Cancelled invoices (starts with 'C'):", cancellations)

print("\nNumeric summary (Quantity & Price):")
print(df[["Quantity", "Price"]].describe())
print("\nRows with negative Price:")
print(df[df["Price"] < 0])
subset_cols = ["StockCode", "Quantity", "Price", "Customer ID", "Country"]
near_dups = df.duplicated(subset=subset_cols, keep=False).sum()
print("\nRows matching on item/qty/price/customer/country:", near_dups)

print("\nCount of rows with Price == 0:", (df["Price"] == 0).sum())
print("Top 10 descriptions where Price == 0:")
print(df[df["Price"] == 0]["Description"].value_counts(dropna=False).head(10))
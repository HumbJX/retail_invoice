from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "processed" / "retail.db"
SQL_DIR = BASE_DIR / "sql"

sql_files = sorted(SQL_DIR.glob("*.sql"))

with sqlite3.connect(DB_PATH) as conn:
    for sql_file in sql_files:
        print(f"\n=== {sql_file.name} ===")
        query = sql_file.read_text(encoding="utf-8")
        result = pd.read_sql_query(query, conn)
        print(result.to_string(index=False))

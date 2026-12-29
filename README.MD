# Retail Invoice ETL & SQL Analysis

A Junior Data Analytics / Data Engineering project that cleans real retail invoice data with Python (`pandas`), loads it into SQLite, and answers business questions with SQL.

## Dataset
- **Source:** [Online Retail II UCI (Kaggle)](https://www.kaggle.com/datasets/mashlyn/online-retail-ii-uci)
- **Period:** Dec 2009 – Dec 2011 (`2011-12` is partial, ends Dec 9)
- **Raw size:** `1,067,371` rows × `8` columns (`data/raw/online_retail_II.csv`, gitignored)

## Key Cleaning Decisions
- **Exact duplicates (`34,335`):** dropped (`1,033,036` rows left).
- **Cancelled rows (`19,104` after dedup):** kept with flag `is_cancelled = 1`.
- **Adjustments (`price <= 0`, `6,019` after dedup):** kept with flag `is_adjustment = 1` (includes 5 `Adjust bad debt` write-offs totaling `-158,676.14`).
- **Missing `Customer ID` (`228,488` regular sales):** kept — equals **£3,101,456.18 (~15.15%)** of gross regular sales.

## Key SQL Findings
- **Gross regular sales:** `£20,476,260.43` (`1,007,913` rows)
- **Returns / cancellations:** `-£1,462,050.61` (~7.14% of gross sales)
- **Net revenue (excl. adjustments):** `£19,014,209.82`
- **Seasonality:** peaks in November (`2010-11`: `£1.46M`, `2011-11`: `£1.50M`); weakest full months in February.
- **Geography:** UK accounts for ~85% of gross sales; Netherlands beats Germany and France with fewer invoices (larger wholesale orders).

## How to Run
1. Put `online_retail_II.csv` into `data/raw/`.
2. `pip install -r requirements.txt`
3. `python src/etl.py`
4. Run queries in `sql/` via `python src/run_sql.py` (change the file name inside `SQL_PATH`).

## Summary Table (`01_analytics.sql`)
| Row Type | Rows | Total Amount (£) |
| --- | ---: | ---: |
| `regular_sale` | 1,007,913 | 20,476,260.43 |
| `cancelled` | 19,104 | -1,462,050.61 |
| `adjustment` | 6,019 | -158,676.14 |

## Missing `customer_id` Impact (`02_missing_customer.sql`)
| Customer Status | Rows | Sales Amount (£) | Share of Sales |
| --- | ---: | ---: | ---: |
| `HAS_CUSTOMER_ID` | 779,425 | 17,374,804.25 | 84.85% |
| `NO_CUSTOMER_ID` | 228,488 | 3,101,456.18 | 15.15% |

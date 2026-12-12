# Week 2 — Retail Sales Analysis with Python and SQL

Covers the SQL syllabus and Python practice questions using the Global Superstore 2016 Orders dataset instead of the linked sample database.

## Run
Download the [source workbook](https://github.com/hshariq/Global-Superstore-2016-Power-BI/raw/main/global_superstore_2016.xlsx). Install dependencies with `pip install -r requirements.txt`, then run `python analysis.py /path/to/global_superstore_2016.xlsx` from this folder. A CSV with the same columns also works. SQLite is built into Python.

## Coverage
CSV loading, basic info, missing values, duplicates, category revenue, multi-column sorting, numerical correlation, SQL joins, top customers, average order value, filtering, aggregation, subqueries and CASE.

Sales is treated as revenue. Average order value is calculated per distinct order. Missing postal codes are marked Unknown; missing essential fields are removed. Generated data and database are not committed.

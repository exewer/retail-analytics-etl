"""Transactional full-refresh SQLite warehouse and analytical views."""
import sqlite3
from pathlib import Path
from contextlib import closing
import pandas as pd
from .transform import Batch

SCHEMA = """CREATE TABLE IF NOT EXISTS sales (
order_id TEXT PRIMARY KEY, order_date TEXT NOT NULL, product TEXT NOT NULL,
category TEXT NOT NULL, quantity INTEGER NOT NULL CHECK(quantity > 0),
unit_price_cents INTEGER NOT NULL CHECK(unit_price_cents > 0));"""
QUERIES = {
    "monthly_sales": "SELECT substr(order_date,1,7) AS month, COUNT(*) AS orders, SUM(quantity) AS units, SUM(quantity*unit_price_cents) AS revenue_cents FROM sales GROUP BY 1 ORDER BY 1",
    "category_sales": "SELECT category, COUNT(*) AS orders, SUM(quantity) AS units, SUM(quantity*unit_price_cents) AS revenue_cents FROM sales GROUP BY category ORDER BY revenue_cents DESC, category",
    "summary": "SELECT COUNT(*) AS orders, COALESCE(SUM(quantity),0) AS units, COALESCE(SUM(quantity*unit_price_cents),0) AS revenue_cents FROM sales",
}

def load(batch: Batch, database: Path) -> None:
    database.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(database)) as conn, conn:
        conn.execute(SCHEMA)
        conn.execute("DELETE FROM sales")
        conn.executemany("INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?)", batch.accepted.itertuples(index=False, name=None))

def reports(database: Path, output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(database)) as conn:
        for name, query in QUERIES.items():
            frame = pd.read_sql_query(query, conn)
            frame["revenue_eur"] = frame["revenue_cents"] / 100
            frame.to_csv(output / f"{name}.csv", index=False)

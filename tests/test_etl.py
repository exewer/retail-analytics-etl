import sqlite3
import pandas as pd
import pytest
from retail_etl.extract import extract, COLUMNS
from retail_etl.transform import transform
from retail_etl.pipeline import run

def sample(*rows):
    return pd.DataFrame(rows, columns=COLUMNS)

VALID = ("001", "2025-01-01", "Mug", "Home", "2", "12.99")

def test_money_and_id():
    batch = transform(sample(VALID))
    assert batch.accepted.iloc[0].unit_price_cents == 1299
    assert batch.accepted.iloc[0].order_id == "001"

@pytest.mark.parametrize("index,value", [(1,"bad"),(4,"0"),(4,"-1"),(4,"1.5"),(5,"NaN"),(5,"1.001"),(5,"-1"),(2,"")])
def test_invalid(index, value):
    row = list(VALID)
    row[index] = value
    batch = transform(sample(row))
    assert batch.accepted.empty and len(batch.rejected) == 1

def test_duplicate():
    batch = transform(sample(VALID, VALID))
    assert len(batch.accepted) == len(batch.rejected) == 1

def test_missing_columns(tmp_path):
    file = tmp_path / "bad.csv"
    file.write_text("order_id\n1\n")
    with pytest.raises(ValueError, match="Missing columns"):
        extract(file)

def test_pipeline_refresh(tmp_path):
    source, db, output = tmp_path / "sales.csv", tmp_path / "db.sqlite", tmp_path / "reports"
    sample(VALID, VALID).to_csv(source, index=False)
    for _ in range(2):
        assert run(source, db, output) == {"accepted": 1, "rejected": 1}
    with sqlite3.connect(db) as conn:
        assert conn.execute("SELECT COUNT(*) FROM sales").fetchone()[0] == 1
    assert pd.read_csv(output / "summary.csv").iloc[0].revenue_cents == 2598
    sample().to_csv(source, index=False)
    with pytest.raises(ValueError, match="No valid records"):
        run(source, db, output)
    with sqlite3.connect(db) as conn:
        assert conn.execute("SELECT COUNT(*) FROM sales").fetchone()[0] == 1

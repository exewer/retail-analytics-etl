"""Read source records without coercing identifiers."""
from pathlib import Path
import pandas as pd

COLUMNS = ("order_id", "order_date", "product", "category", "quantity", "unit_price")

def extract(path: Path) -> pd.DataFrame:
    frame = pd.read_csv(path, dtype="string", keep_default_na=False)
    missing = set(COLUMNS) - set(frame.columns)
    if missing:
        raise ValueError(f"Missing columns: {', '.join(sorted(missing))}")
    return frame.loc[:, list(COLUMNS)].copy()

"""Validate records and represent money in integer cents."""
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
import pandas as pd
from .extract import COLUMNS

@dataclass(frozen=True)
class Batch:
    accepted: pd.DataFrame
    rejected: pd.DataFrame

def transform(frame: pd.DataFrame) -> Batch:
    accepted, rejected = [], []
    seen = set()
    for row in frame.to_dict("records"):
        row = {k: str(v).strip() for k, v in row.items()}
        try:
            if not all(row.values()):
                raise ValueError("empty field")
            date = pd.to_datetime(row["order_date"], format="%Y-%m-%d", errors="raise")
            quantity = int(row["quantity"])
            price = Decimal(row["unit_price"])
            if not price.is_finite() or not (0 < price <= 1_000_000) or price != price.quantize(Decimal("0.01")):
                raise ValueError("invalid unit price")
            if not 0 < quantity <= 100_000:
                raise ValueError("invalid quantity")
            if row["order_id"] in seen:
                raise ValueError("duplicate order_id")
            cents = int(price * 100)
            accepted.append((row["order_id"], date.strftime("%Y-%m-%d"), row["product"], row["category"], quantity, cents))
            seen.add(row["order_id"])
        except (ValueError, InvalidOperation, OverflowError) as exc:
            rejected.append({**row, "reason": str(exc)})
    return Batch(pd.DataFrame(accepted, columns=[*COLUMNS[:-1], "unit_price_cents"]), pd.DataFrame(rejected, columns=[*COLUMNS, "reason"]))

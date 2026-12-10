"""Generate deterministic synthetic records; no personal data."""
import csv
import random
from pathlib import Path
from datetime import date, timedelta

def main():
    rng = random.Random(42)
    products = [("Keyboard", "Electronics", "49.90"), ("Notebook", "Stationery", "4.50"), ("Mug", "Home", "12.99"), ("Mouse", "Electronics", "24.90"), ("Pen", "Stationery", "2.10")]
    path = Path(__file__).with_name("sales.csv")
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["order_id", "order_date", "product", "category", "quantity", "unit_price"])
        for i in range(1000):
            product, category, price = rng.choice(products)
            writer.writerow([f"O{i:05}", date(2025, 1, 1) + timedelta(days=rng.randrange(365)), product, category, rng.randint(1, 5), price])
        writer.writerow(["BAD1", "2025-01-01", "Mug", "Home", -1, "12.99"])
        writer.writerow(["BAD2", "invalid", "Mug", "Home", 1, "12.99"])
        writer.writerow(["O00000", "2025-01-01", "Mug", "Home", 1, "12.99"])

if __name__ == "__main__":
    main()

import argparse
import logging
from pathlib import Path
from .pipeline import run

def main() -> None:
    parser = argparse.ArgumentParser(description="Retail ETL")
    parser.add_argument("--source", type=Path, default=Path("data/sales.csv"))
    parser.add_argument("--database", type=Path, default=Path("output/retail.db"))
    parser.add_argument("--output", type=Path, default=Path("output"))
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    try:
        logging.info("ETL complete: %s", run(args.source, args.database, args.output))
    except (ValueError, OSError) as exc:
        parser.exit(1, f"ETL failed: {exc}\n")

if __name__ == "__main__":
    main()

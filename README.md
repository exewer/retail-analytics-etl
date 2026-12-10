# Retail Analytics ETL Pipeline

A reproducible Python and SQL pipeline that turns synthetic retail transactions into validated data and business-ready reports.

## Overview

The project demonstrates ingestion, data quality checks, transactional loading, SQL aggregation, reproducibility and automated testing. Each source row represents one single-product order. All amounts are in EUR; no personal or real customer data is used.

```mermaid
flowchart LR
    A[CSV source] --> B[Extract]
    B --> C[Validate and transform]
    C --> D[SQLite warehouse]
    C --> E[Rejected rows CSV]
    D --> F[SQL reports]
    F --> G[BI-ready CSV files]
```

## Stack

Python 3.10+, pandas, SQLite, pytest, Docker, GitHub Actions.

## Quick start

From the repository root, create a virtual environment:

```bash
python -m venv .venv
```

Activate it with `source .venv/bin/activate` (Linux/macOS) or `.venv\Scripts\Activate.ps1` (Windows PowerShell). Then:

```bash
python -m pip install -e ".[dev]"
retail-etl
pytest -q
```

Custom paths:

```bash
retail-etl --source data/sales.csv --database output/retail.db --output output
```

Docker alternative (Linux/macOS shell):

```bash
docker build -t retail-etl .
docker run --rm -v "$(pwd)/output:/app/output" retail-etl
```

Regenerate the deterministic sample dataset: `python data/generate.py`.

## Example results

For the bundled dataset (1,003 rows):

| Metric | Value |
| --- | ---: |
| Accepted orders | 1,000 |
| Rejected records | 3 |
| Units sold | 3,046 |
| Revenue | €56,884.28 |

| Category | Revenue (EUR) |
| --- | ---: |
| Electronics | 45,401.00 |
| Home | 7,430.28 |
| Stationery | 4,053.00 |

Generated files are stored in `output/` (ignored by Git). Sample outputs are checked in under [`examples/`](examples/).

| File | Purpose |
| --- | --- |
| `retail.db` | SQLite database with the validated sales table |
| `summary.csv` | Total orders, units, revenue |
| `monthly_sales.csv` | Monthly trends |
| `category_sales.csv` | Category performance |
| `rejected.csv` | Invalid rows with rejection reasons |

## Repository structure

```text
src/retail_etl/       # ETL modules and CLI
data/               # Synthetic dataset and generator
tests/              # Unit and integration tests
sql/                # Example analyst queries
examples/           # Reproducible sample reports
docs/               # Architecture and BI integration notes
.github/workflows/  # Automated CI
```

## Design decisions

- **Single responsibility:** extraction, transformation, persistence, orchestration and CLI are separate modules.
- **Dependency inversion:** the orchestrator accepts replaceable stage functions, allowing isolated tests without a framework.
- **KISS:** SQLite and a simple command-line interface avoid infrastructure that is unnecessary for this dataset.
- **DRY:** shared input schema and centralized reporting queries.
- **Data quality:** missing fields, invalid dates, nonpositive quantities, invalid prices and duplicate identifiers are rejected. The first valid occurrence of an ID wins.
- **Correctness:** monetary amounts are stored as integer cents; database replacement is transactional. A batch with no valid rows does not overwrite existing sales.
- **Idempotency:** re-running the same complete input replaces the same sales snapshot without accumulating duplicates.

See [architecture notes](docs/architecture.md) and [Power BI integration](docs/power-bi.md).

## Scope and limitations

This is a local batch-processing demonstration, not a production service. Full refresh assumes the source contains the complete snapshot. Reports and rejected CSV files are not committed atomically with the database. Concurrent writers, incremental ingestion, monitoring and cloud deployment are outside the current scope. Power BI integration is documented; no PBIX file is included.

## License

MIT. See [LICENSE](LICENSE).

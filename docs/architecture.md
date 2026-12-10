# Architecture and data contract

## Data contract

| Field | Rule |
| --- | --- |
| order_id | Nonempty string, unique among accepted records |
| order_date | Date parsed using YYYY-MM-DD format |
| product | Nonempty string |
| category | Nonempty string |
| quantity | Integer from 1 to 100,000 |
| unit_price | Finite positive decimal, at most two significant fractional digits, up to 1,000,000 EUR |

Whitespace around source fields is removed. Missing required headers fail the batch. Invalid rows are written to the rejection report. Extra source columns are ignored.

## Responsibilities

`extract` reads the CSV as strings to preserve identifiers. `transform` produces accepted and rejected frames without modifying the input. `warehouse` loads data and computes reports. `pipeline` coordinates the stages. `cli` handles command-line paths and logging.

SOLID principles are applied pragmatically: single responsibilities and injected callables; no forced inheritance hierarchy. Replacement implementations should preserve the stage contract. KISS and DRY guide the choice of a small number of modules and shared schema constants.

The SQLite table uses a primary key and positive-value checks. A full snapshot is loaded inside a transaction; an insertion failure rolls back the replacement. CSV reports are separate side effects. An all-invalid batch preserves the existing database but updates the rejection report. Do not treat old reports as fresh after a failed run.

## Further development

For larger workloads consider vectorized validation, incremental loading, a PostgreSQL target, orchestration and batch manifests. A cloud version could use Azure Data Factory and managed storage. These are future extensions, not implemented features.

"""Coordinate independent ETL stages through injectable callables."""
from pathlib import Path
from .extract import extract
from .transform import transform
from .warehouse import load, reports

def run(source: Path, database: Path, output: Path, *, reader=extract, cleaner=transform, writer=load, reporter=reports) -> dict[str, int]:
    batch = cleaner(reader(source))
    output.mkdir(parents=True, exist_ok=True)
    batch.rejected.to_csv(output / "rejected.csv", index=False)
    if batch.accepted.empty:
        raise ValueError("No valid records; warehouse unchanged")
    writer(batch, database)
    reporter(database, output)
    return {"accepted": len(batch.accepted), "rejected": len(batch.rejected)}

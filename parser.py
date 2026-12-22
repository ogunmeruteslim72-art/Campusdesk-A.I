import csv
from pathlib import Path

def read_csv_rows(path: str | Path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

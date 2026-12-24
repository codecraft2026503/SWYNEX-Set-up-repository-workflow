"""Validate pipeline run data. Usage: python scripts/validate.py <file.csv>"""
import csv
import re
import sys

FIELDS = ["run_id", "stage", "status", "duration_seconds", "version"]
STAGES = {"received", "processing", "shipped", "complete"}
STATUSES = {"pending", "open", "closed"}


def validate(path):
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            header, rows = reader.fieldnames, list(reader)
    except FileNotFoundError:
        return [f"file not found: {path}"], 0

    if header != FIELDS:
        return [f"header must be {FIELDS}, got {header}"], 0
    if not rows:
        return ["no data rows"], 0

    errors = []
    for line, row in enumerate(rows, start=2):
        if any(not (row[k] or "").strip() for k in FIELDS):
            errors.append(f"line {line}: missing value")
            continue
        if row["stage"] not in STAGES:
            errors.append(f"line {line}: unknown stage '{row['stage']}'")
        if row["status"] not in STATUSES:
            errors.append(f"line {line}: unknown status '{row['status']}'")
        if not re.fullmatch(r"\d+", row["duration_seconds"]):
            errors.append(f"line {line}: duration_seconds must be a whole number >= 0")
        if not re.fullmatch(r"Version \d+", row["version"]):
            errors.append(f"line {line}: version must look like Version 1")
    return errors, len(rows)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    errors, count = validate(sys.argv[1])
    if errors:
        print("FAIL")
        print("\n".join(errors))
        sys.exit(1)
    print(f"PASS: {count} records valid")

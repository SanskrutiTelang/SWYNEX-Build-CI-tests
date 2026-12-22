import csv
import re
import sys
from pathlib import Path

FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]

STAGES = {"received", "processing", "shipped", "complete"}
STATUSES = {"open", "pending", "closed"}
VERSIONS = {f"Version {i}" for i in range(1, 6)}


def lint_csv(file_path):
    path = Path(file_path)

    if not path.is_file():
        return ["Input file is missing"]

    errors = []
    seen_ids = set()

    try:
        with path.open(
            "r", encoding="utf-8-sig", newline=""
        ) as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != FIELDS:
                return ["Invalid CSV header"]

            rows = list(reader)

    except (OSError, UnicodeError, csv.Error) as exc:
        return [f"Cannot read CSV: {exc}"]

    if not rows:
        return ["CSV contains no records"]

    for line, row in enumerate(rows, start=2):

        if None in row:
            errors.append(f"Line {line}: extra fields")
            continue

        if any(
            row.get(field) is None
            or not row[field].strip()
            for field in FIELDS
        ):
            errors.append(f"Line {line}: missing value")
            continue

        run_id = row["run_id"]

        if not re.fullmatch(r"RUN-\d{4}", run_id):
            errors.append(f"Line {line}: invalid run_id")

        if run_id in seen_ids:
            errors.append(f"Line {line}: duplicate run_id")

        seen_ids.add(run_id)

        if row["stage"] not in STAGES:
            errors.append(f"Line {line}: invalid stage")

        if row["status"] not in STATUSES:
            errors.append(f"Line {line}: invalid status")

        if row["version"] not in VERSIONS:
            errors.append(f"Line {line}: invalid version")

        if not re.fullmatch(r"[0-9]+", row["duration_seconds"]):
            errors.append(f"Line {line}: invalid duration")

    return errors


def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/lint_csv.py <csv-file>")
        return 2

    errors = lint_csv(sys.argv[1])

    if errors:
        print("LINT GATE: FAIL")
        for error in errors:
            print(error)
        return 1

    print("LINT GATE: PASS")
    print("All CSV records satisfy the constraints.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
import csv
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SOURCE = ROOT / "input" / "practice-data.csv"
OUTPUT = ROOT / "output"

OUTPUT.mkdir(exist_ok=True)


def run_lint(path):
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "lint_csv.py"),
            str(path)
        ],
        capture_output=True,
        text=True,
        cwd=ROOT
    )

    return result.returncode, result.stdout + result.stderr


def main():
    results = []
    logs = []

    with tempfile.TemporaryDirectory() as temp:
        temp = Path(temp)

        # T01: Normal supplied input
        normal = SOURCE

        # T02: Missing input
        missing = temp / "missing.csv"

        # T03: Synthetic invalid stage
        invalid = temp / "invalid.csv"

        with SOURCE.open(
            "r", encoding="utf-8-sig", newline=""
        ) as file:
            reader = csv.DictReader(file)
            fields = reader.fieldnames
            rows = list(reader)

        rows[0]["stage"] = "invalid_stage"

        with invalid.open(
            "w", encoding="utf-8", newline=""
        ) as file:
            writer = csv.DictWriter(
                file, fieldnames=fields
            )
            writer.writeheader()
            writer.writerows(rows)

        cases = [
            ("T01", "Normal input", normal, "Accept"),
            ("T02", "Missing input", missing, "Reject"),
            ("T03", "Invalid stage", invalid, "Reject")
        ]

        for test_id, name, path, expected in cases:

            code, log = run_lint(path)

            observed = "Accept" if code == 0 else "Reject"

            passed = (
                (expected == "Accept" and code == 0
                 and "LINT GATE: PASS" in log)
                or
                (expected == "Reject" and code == 1
                 and "LINT GATE: FAIL" in log)
            )

            if test_id == "T02":
                passed = passed and "Input file is missing" in log

            if test_id == "T03":
                passed = passed and "invalid stage" in log

            status = "PASS" if passed else "FAIL"

            print(
                f"{test_id}: {status} | "
                f"Expected: {expected} | "
                f"Observed: {observed}"
            )

            results.append({
                "test_id": test_id,
                "test_case": name,
                "expected": expected,
                "observed": observed,
                "pass_fail": status,
                "evidence": "test-log.txt"
            })

            logs.append(
                f"{test_id} - {name}\n"
                f"Exit code: {code}\n"
                f"{log}\n"
                f"Result: {status}\n"
            )

    with (OUTPUT / "validation-results.csv").open(
        "w", encoding="utf-8", newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "test_id",
                "test_case",
                "expected",
                "observed",
                "pass_fail",
                "evidence"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    (OUTPUT / "test-log.txt").write_text(
        "\n".join(logs),
        encoding="utf-8"
    )

    all_passed = all(
        row["pass_fail"] == "PASS"
        for row in results
    )

    if all_passed:
        shutil.copyfile(
            SOURCE,
            OUTPUT / "validated-practice-data.csv"
        )
        print("ALL TESTS PASSED")
        return 0

    print("TEST GATE FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
# Delivery Pipeline – Build CI Tests

## 1. Project Overview

This simulated delivery pipeline implements automated CSV lint and test gates using Python and GitHub Actions CI configuration.

The project uses fictional practice data only. No production systems, real customer records or credentials are required.

## 2. Objective

- Validate supplied practice data.
- Implement a CSV lint gate.
- Implement an automated test gate.
- Test valid and invalid input scenarios.
- Generate reproducible validation evidence.
- Document assumptions, decisions and limitations.

## 3. Tools Used

- Python 3.11 or compatible Python 3 version
- Python standard library
- VS Code
- GitHub Actions CI configuration
- CSV files

No external Python packages are required.

## 4. Input Files

### practice-data.csv

Supplied synthetic practice input containing 24 records and five fields.

### data-dictionary.csv

Supplied field definitions and units.

### Input Schema

| Field | Description |
|---|---|
| run_id | Synthetic identifier stored as text |
| stage | Fictional delivery stage |
| status | Fictional build status |
| duration_seconds | Duration in seconds |
| version | Fictional version label |

## 5. Assumptions and Decisions

- The original supplied input is preserved without modification.
- All five fields are mandatory.
- Run IDs must follow the RUN-0000 format.
- Run IDs must be unique.
- Allowed stages are received, processing, shipped and complete.
- Allowed statuses are open, pending and closed.
- Allowed versions are Version 1 through Version 5.
- Duration must be a non-negative integer in seconds.
- Missing values are rejected instead of being silently replaced.
- Allowed values and uniqueness requirements are project validation assumptions.
- Negative test inputs are generated synthetically in temporary directories.
- Python standard library is used to avoid external dependencies.

## 6. Project Structure

```text
build-ci-tests/
├── .github/
│   └── workflows/
│       └── ci.yml
├── input/
│   ├── practice-data.csv
│   └── data-dictionary.csv
├── scripts/
│   └── lint_csv.py
├── tests/
│   └── test_ci.py
├── output/
│   ├── validation-results.csv
│   ├── test-log.txt
│   └── validated-practice-data.csv
├── README.md
└── .gitignore
```

## 7. Original-to-Output Workflow

1. Read the supplied practice-data.csv.
2. Validate the CSV header and required fields.
3. Check field formats, allowed values and unique identifiers.
4. Run normal and negative test cases.
5. Compare expected and observed results.
6. Generate validation-results.csv and test-log.txt.
7. Copy the original input to validated-practice-data.csv only when all tests pass.

The validated output is an unchanged copy of the accepted input.

## 8. Lint Gate

The lint gate checks:

- File existence
- Correct CSV header
- Non-empty records
- Required field values
- Run ID format
- Duplicate run IDs
- Valid stages
- Valid statuses
- Valid versions
- Non-negative integer duration

Exit code 0 indicates acceptance.

Exit code 1 indicates validation failure.

Exit code 2 indicates incorrect command usage.

## 9. Test Gate

| Test ID | Scenario | Expected Result |
|---|---|---|
| T01 | Normal supplied input | Accept |
| T02 | Missing input file | Reject |
| T03 | Invalid stage | Reject |

The automated test script compares actual results against expected results and records PASS or FAIL.

Observed results are generated during execution and saved in output/validation-results.csv.

Detailed command output is saved in output/test-log.txt.

## 10. Setup and Execution

Install Python 3 and open the project directory in PowerShell.

Check Python:

```powershell
python --version
```

Run the lint gate:

```powershell
python scripts/lint_csv.py input/practice-data.csv
```

Run the test gate:

```powershell
python tests/test_ci.py
```

Review generated evidence:

```powershell
Get-Content output/validation-results.csv
Get-Content output/test-log.txt
```

## 11. CI Configuration

The CI configuration is located at .github/workflows/ci.yml.

It defines:

- Repository checkout
- Python environment setup
- CSV lint gate
- Automated test gate
- Validation evidence upload

The workflow supports push, pull request and manual triggers.

Local execution provides the validation evidence for this simulated assignment. Hosted CI execution requires an authorized repository and is not required for local reproduction.

## 12. Limitations

- Validation is limited to the supplied CSV schema and documented constraints.
- The three test cases cover representative positive and negative scenarios, not every possible invalid input.
- No deployment or production integration is included.
- Hosted CI execution is not demonstrated unless separately authorized.
- No performance or load testing is included.

## 13. Data Safety

Only supplied fictional practice data and synthetic negative test cases are used.

No passwords, API keys, personal information or production records are included.

## 14. Validation Evidence

The output directory contains:

- validation-results.csv: Expected and observed test results.
- test-log.txt: Actual lint execution output and exit codes.
- validated-practice-data.csv: Accepted working copy of the original input.

Review the generated evidence after executing the test gate.
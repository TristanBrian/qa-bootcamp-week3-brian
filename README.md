# QA Bootcamp: Week 3

A collection of Python fundamentals, SQL data-quality checks, API testing, database validation exercises and AI testing experiments completed during Week 3 of the Tana QA Bootcamp.

## What's in here

| Folder/File | Purpose |
|---|---|
| `data/` | SQLite database for an online hardware shop |
| `sql/` | SQL queries for data-quality validation |
| `python_basics/` | Python practice scripts |
| `src/` | Python modules, chatbot and mock support agent |
| `tests/` | Current automated capstone tests |
| `exercises_prior_week/` | Automated tests from earlier bootcamp exercises |
| `experiments/` | API request exercises and chatbot testing experiments |
| `screenshots/` | Evidence of test execution and results |

## Requirements

- Python 3.9 or newer
- pip
- Git

## Setup

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it on Linux or macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Tests and Experiments

Run the current capstone test suite:

```bash
pytest
```

Run the chatbot experiments:

```bash
pytest experiments/
```

Use verbose output:

```bash
pytest -v -s
```

Capture test output:

```bash
pytest -v 2>&1 | tee test-run-output.txt
```

Some tests use strict expected failures (`xfail(strict=True)`) to document known defects. If an expected defect is fixed and the test unexpectedly passes, pytest reports XPASS and fails the suite.

## Week 3 Exercises

### 1. SQL Data Quality Checks

Added `sql/data-quality.sql` with checks covering:

- Orders referencing customers that do not exist.
- Duplicate customer email addresses.
- Invalid order quantities.
- Products with negative stock.
- Orders without order items.
- Order total mismatches.

### 2. Python Fundamentals

Added Python practice scripts in `python_basics/` covering:

- Conditionals.
- Dictionaries.
- Functions.
- Safe dictionary access and fallback values.

### 3. Profile Validator

Added `src/profile_validator.py`, implementing notification preference validation.

The implementation safely handles missing or empty settings using dictionary `.get()` and fallback values.

### 4. Pytest Fundamentals

Earlier exercises covered basic assertions, parameterized tests and profile validator behaviour.

These tests are preserved in `exercises_prior_week/`.

### 5. API Testing with Requests

Earlier exercises covered:

- Products endpoint HTTP status validation.
- Product response structure.
- Product names and prices.
- Request timeouts.

The original exercise tests are preserved in `exercises_prior_week/`.

### 6. Cart API Testing and Fixtures

Earlier cart exercises used a reusable fixture to create and delete carts.

They covered:

- Successful product addition.
- Cart contents and product quantity.
- Missing quantity validation.
- Cleanup after successful and failing tests.

The original exercise tests are preserved in `exercises_prior_week/`.

### 7. Database Data Quality Testing

Earlier exercises used a read-only SQLite fixture to validate:

- Orders belonging to existing customers.
- Unique customer email addresses.

The sample database contained existing data-quality violations, including orphan orders and duplicate email groups.

### 8. Chatbot Testing Experiments

Added `experiments/test_chatbot_rules.py` to evaluate chatbot responses against the store's returns policy.

The experiments cover:

- Rule-based response validation.
- Similarity-based comparison against reference answers.
- Classification of correct and incorrect responses.
- Pass-at-k testing to evaluate response consistency.

### 9. Mock Support Agent Testing

Earlier exercises added parametrized tests for the mock support agent.

They evaluated tool selection, arguments, order status changes and maximum execution steps. The original tests are preserved in `exercises_prior_week/`.

## Week 3 Independent QA Capstone

The capstone focuses on two testing areas:

1. Toolshop API.
2. Shop database.

The AI features were excluded from the capstone to prioritise deterministic tests with clearly defined expected results.

### A. Toolshop API

Added `tests/test_capstone_api.py`.

The tests use the API specification as their expected-result source.

Coverage includes:

- Invalid cart request bodies and schema validation.
- Valid cart request control.
- Cart deletion and subsequent resource retrieval.
- Independent test data creation and cleanup.

Known API defects:

- **F3:** Missing required fields return HTTP 302 with an HTML redirect instead of the documented HTTP 422.
- **F4:** A string value for `quantity` is accepted and coerced instead of being rejected as an invalid type.

These known defects are marked as strict expected failures.

### B. Shop Database

Added `tests/test_capstone_db.py`.

The database is accessed in read-only mode. No database contents are modified.

Coverage includes:

- Referential integrity across order items, products, orders and customers.
- Negative values across prices, stock, quantities and order totals.

Known database defects:

- **F1:** Three orders reference customer IDs that do not exist.
- **F2:** Two order items contain negative quantities.

These known defects are marked as strict expected failures.

### Capstone Test Results

The recorded test run produced:

| Result | Count |
|---|---:|
| Passed | 8 |
| Expected failures | 5 |
| Unexpected failures | 0 |
| Total | 13 |

The five expected failures represent four documented defect categories. The missing-field API cases account for two of the five expected failures.

Test output is saved in `test-run-output.txt`.

## Test Evidence

Screenshots and test execution evidence are stored in `screenshots/`.

The capstone test output is also retained in `test-run-output.txt`.

CI execution evidence and the pull request link are provided on the capstone deliverables page.
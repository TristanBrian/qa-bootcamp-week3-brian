
# QA Bootcamp: Week 3

A collection of Python fundamentals, SQL data-quality checks, API tests and database validation exercises completed during Week 3 of the Tana QA Bootcamp.

## What's in here

| Folder | Purpose |
|---|---|
| `data/` | SQLite database for an online hardware shop |
| `sql/` | SQL queries for data-quality validation |
| `python_basics/` | Python practice scripts |
| `src/` | Python modules being tested |
| `tests/` | Automated pytest tests |
| `experiments/` | API request exercises |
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

## Running the tests

Run the complete test suite:

```bash
python -m pytest -v -s
```

Run individual test files:

```bash
python -m pytest tests/test_pytest_basics.py -v
python -m pytest tests/test_profile_validator.py -v
python -m pytest tests/test_api.py -v
python -m pytest tests/test_cart.py -v -s
python -m pytest tests/test_shop_data.py -v -s
```

## Week 3 Exercises

### 1. SQL Data Quality Checks

Added `sql/data-quality.sql` with checks covering:

- Orders referencing customers that do not exist.
- Duplicate customer email addresses.
- Invalid order quantities.
- Products with negative stock.
- Orders without order items.
- An additional check for order total mismatches.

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

Added automated tests covering basic assertions, parameterized tests and profile validator behaviour.

The profile validator tests include notification settings that are enabled, missing, empty or set to `None`.

### 5. API Testing with Requests

Added `experiments/requests_get.py` to practise making GET requests using Python Requests.

Added `tests/test_api.py` to validate:

- The products endpoint returns HTTP 200.
- The API returns a positive product total.
- The first product contains a name and price.

Requests use a 10-second timeout.

### 6. Cart API Testing and Fixtures

Added `tests/conftest.py` with a reusable cart fixture.

The fixture creates a cart before each test and deletes it afterwards using pytest teardown.

Added `tests/test_cart.py` to verify:

- Successful product addition to a cart.
- Cart contents and product quantity.
- Missing quantity validation returns HTTP 422.
- Automatic cleanup after successful and failing tests.

The cleanup behaviour was verified by deliberately causing a test failure and independently confirming that the deleted cart returned HTTP 404.

### 7. Database Data Quality Testing

Added a read-only SQLite database fixture in `tests/conftest.py`.

Added `tests/test_shop_data.py` to automate two SQL data-quality rules:

- Every order must belong to an existing customer.
- No two customers should share an email address.

The current sample database contains existing violations:

- 3 orphan orders.
- 2 duplicate customer email groups.

These two tests are expected to fail because they successfully identify existing data-quality problems. The database is opened in read-only mode.

## Test Evidence

Screenshots documenting the exercises and test results are stored in `screenshots/`.

They include Python and pytest execution, API responses, cart cleanup verification and database data-quality test results.

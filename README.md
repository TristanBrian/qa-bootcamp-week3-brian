# QA Bootcamp: Week 3

A collection of Python fundamentals, SQL data-quality checks, API tests, database validation exercises and AI testing experiments completed during Week 3 of the Tana QA Bootcamp.

## What's in here

| Folder | Purpose |
|---|---|
| `data/` | SQLite database for an online hardware shop |
| `sql/` | SQL queries for data-quality validation |
| `python_basics/` | Python practice scripts |
| `src/` | Python modules, chatbot and mock support agent |
| `tests/` | Automated pytest regression tests |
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

The project separates automated regression tests from exploratory testing experiments.

Run the regression tests in `tests/`:

```bash
pytest
```

Run the experiments in `experiments/`:

```bash
pytest experiments/
```

Use verbose output when you need to inspect individual test results:

```bash
pytest -v -s
```

Some tests are expected to fail because they identify existing data-quality violations or deliberate mock-agent behavioural problems. These failures are documented in the relevant sections below.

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

### 8. Chatbot Testing Experiments

Added `experiments/test_chatbot_rules.py` to evaluate chatbot responses against the store's returns policy.

The experiments cover:

- Rule-based response validation.
- Similarity-based comparison against reference answers.
- Classification of correct and incorrect responses.
- Pass-at-k testing to evaluate response consistency across multiple runs.

The experiments help identify policy violations, missing information and unsupported claims in chatbot responses.

### 9. Mock Support Agent Testing

Added `tests/test_agent.py` with parametrized tests for the mock customer support agent.

The tests evaluate:

- Correct tool selection and prevention of forbidden tool calls.
- Exact tool arguments, including order IDs and refund amounts.
- Final order statuses and unintended state changes.
- Compliance with the maximum accepted number of tool calls.

Some agent tests are intentionally expected to fail because they expose behavioural problems in the mock agent, including inappropriate refunds, unauthorised cancellations, incorrect argument data types and unnecessary tool calls.

These failures demonstrate why AI agent testing must validate execution traces and resulting system state rather than relying only on final responses.

## Test Evidence

Screenshots documenting the exercises and test results are stored in `screenshots/`.

They include Python and pytest execution, API responses, cart cleanup verification, database data-quality results, chatbot experiments and mock support agent testing.
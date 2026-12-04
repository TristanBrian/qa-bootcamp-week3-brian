
# QA Bootcamp: Week 3

A collection of Python fundamentals, SQL data-quality checks, API testing, database validation exercises and AI testing experiments completed during Week 3 of the Tana QA Bootcamp.

## Repository Structure

| Folder/File | Purpose |
|---|---|
| `data/` | SQLite database for an online hardware shop |
| `sql/` | SQL queries for data-quality validation |
| `python_basics/` | Python practice scripts |
| `src/` | Python modules, chatbot and mock support agent |
| `tests/` | Automated exercises and independent QA capstone tests |
| `exercises_prior_week/` | Preserved tests from earlier bootcamp exercises |
| `experiments/` | API exercises and AI testing experiments, including mock support-agent tests |
| `screenshots/` | Evidence of test execution and results |
| `.github/workflows/` | GitHub Actions CI workflow |

## Requirements

- Python 3.9 or newer
- pip
- Git

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Tests and Experiments

Run the complete automated test suite:

```bash
pytest -v
```

Run the independent capstone tests:

```bash
pytest -v tests/test_capstone_api.py tests/test_capstone_db.py
```

Run the database data-quality tests:

```bash
pytest -v tests/test_shop_data.py
```

Display expected-failure reasons:

```bash
pytest -rx -v
```

Run the chatbot experiments:

```bash
pytest -v experiments/test_chatbot_rules.py
```

Run the mock support-agent experiments separately:

```bash
pytest -v experiments/test_agent.py
```

The mock support-agent tests are nondeterministic because the agent can produce different tool calls and responses across executions. They are retained as experiments rather than included in the deterministic capstone test suite.

Capture a test run:

```bash
pytest -rx -v 2>&1 | tee full-suite-review.txt
```

## Expected-Failure Handling

Known defects are documented using `pytest.mark.xfail(strict=True)`.

Strict expected-failure handling means that if a test marked as expected to fail unexpectedly passes, pytest reports an XPASS and fails the suite. This prompts investigation and prevents a potentially fixed defect from remaining silently classified as unresolved.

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

Python practice scripts cover conditionals, dictionaries, functions, safe dictionary access and fallback values.

### 3. Profile Validator

Added `src/profile_validator.py`, implementing notification preference validation. The implementation handles missing or empty settings using dictionary `.get()` and fallback values.

### 4. Pytest Fundamentals

Earlier exercises covered basic assertions, parameterized tests and profile validator behaviour. These tests are preserved in `exercises_prior_week/`.

### 5. API Testing with Requests

Earlier exercises covered product endpoint status validation, response structure, product names and prices, and request timeouts. The original exercise tests are preserved in `exercises_prior_week/`.

### 6. Cart API Testing and Fixtures

Earlier cart exercises used a reusable fixture to create and delete carts. They covered successful product addition, cart contents, missing quantity validation and cleanup.

The original exercise tests are preserved in `exercises_prior_week/`.

### 7. Database Data Quality Testing

Database exercises used a read-only SQLite connection to validate:

- Orders belonging to existing customers.
- Unique customer email addresses.

The sample database contains existing data-quality violations, including orphan orders and duplicate email groups.

### 8. Chatbot Testing Experiments

Added `experiments/test_chatbot_rules.py` to evaluate chatbot responses against the store's returns policy.

The experiments cover rule-based response validation, similarity-based comparison against reference answers, classification of correct and incorrect responses, and pass-at-k testing.

### 9. Mock Support Agent Testing

The mock support-agent tests are preserved in `experiments/test_agent.py`.

They evaluate tool selection, tool arguments, order status changes and maximum execution steps. They are kept separate from the main test suite because the agent's responses and tool calls can vary between runs.

## Week 3 Independent QA Capstone

The independent capstone focuses on two areas:

1. Toolshop API.
2. Shop database.

The AI features were excluded from the capstone to prioritise deterministic tests with clearly defined expected results and verifiable expected outcomes.

### A. Toolshop API

Implemented in `tests/test_capstone_api.py`.

Expected results are based on the Toolshop API OpenAPI specification.

Coverage includes:

- Validation of missing required fields.
- Validation of the `quantity` data type.
- A valid request control case.
- Cart deletion and subsequent resource retrieval.
- Independent test data creation and cleanup.

Known defects:

- **F3: Missing required fields.** Requests missing `product_id` or `quantity` return HTTP 302 with an HTML redirect instead of the documented HTTP 422 response.
- **F4: Incorrect quantity type accepted.** A string supplied as `quantity` is accepted and the item is added to the cart, despite the specification defining the field as an integer.

### B. Shop Database

Implemented in `tests/test_capstone_db.py`.

The database is accessed in read-only mode. The tests do not modify database contents.

Coverage includes:

- Referential integrity between order items, products, orders and customers.
- Negative-value checks for product prices, stock, order-item quantities, unit prices and order totals.

Known defects:

- **F1: Orphan customer references.** Orders 1, 24 and 48 reference customer IDs 9003, 9002 and 9001, which do not exist in the customers table.
- **F2: Negative order-item quantities.** Item 110 has quantity -2 and item 130 has quantity -1. Their associated orders are pending and cancelled respectively.

### C. Additional Database Integrity Finding

The earlier database data-quality test in `tests/test_shop_data.py` also identifies:

- **F5: Duplicate customer emails.** Two email groups are duplicated: `faraji.bello@example.com` (customer IDs 10 and 29) and `neema.achola@example.com` (customer IDs 6 and 22).

The README's data-integrity requirements identify customer email addresses as unique. The test records this existing violation as a strict expected failure.

## Defect and Failure Table

| ID | Area | Finding | Expected result | Observed result |
|---|---|---|---|---|
| F1 | Database | Orphan customer references | Every order references an existing customer | Three orphan orders |
| F2 | Database | Negative quantities | Order-item quantities are non-negative | Two negative quantities |
| F3 | API | Missing required fields | HTTP 422 | HTTP 302 redirect |
| F4 | API | String quantity accepted | Invalid type rejected with HTTP 422 | HTTP 200 and item added |
| F5 | Database | Duplicate customer emails | Each customer email is unique | Two duplicate email groups |

F1 is detected by both the capstone referential-integrity test and the earlier shop-data test. The repeated detection provides coverage through two different test implementations; it represents one underlying defect.

## Test Results

### Independent Capstone Run

The capstone API and database tests previously produced:

| Result | Count |
|---|---:|
| Passed | 8 |
| Expected failures | 5 |
| Unexpected failures | 0 |
| Total | 13 |

The five expected failures represent four defect categories. F3 accounts for two parametrized cases.

The capstone output is retained in `test-run-output.txt`.

### Final Full-Suite Review

After moving the nondeterministic support-agent tests into `experiments/` and marking the confirmed shop-data defects as strict expected failures, the full test suite produced:

| Result | Count |
|---|---:|
| Passed | 24 |
| Expected failures | 7 |
| Unexpected failures | 0 |
| Total | 31 |

The seven expected failures include repeated detection of F1, two F3 cases, and the individual tests for F2, F4 and F5.

The full-suite output is retained in `full-suite-review.txt`.

## Continuous Integration

GitHub Actions is configured to run the independent API and database capstone tests.

The workflow installs the project dependencies and executes:

```bash
pytest -v tests/test_capstone_api.py tests/test_capstone_db.py
```

The workflow runs on pushes to `main` and `week3-day15`, and on pull requests targeting `main`.

CI execution history:

https://github.com/TristanBrian/qa-bootcamp-week3-brian/actions

## Test Evidence and Deliverables

- Test output: `test-run-output.txt`
- Full-suite review: `full-suite-review.txt`
- Screenshots: `screenshots/`
- CI execution history: GitHub Actions
- Pull request and capstone submission links: available on the capstone deliverables page.

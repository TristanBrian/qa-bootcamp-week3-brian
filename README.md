# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## Week 3: Data Quality and Python

### SQL Data Quality Checks

Added `sql/data-quality.sql` with five checks for orphan orders, duplicate customer emails, invalid order quantities, negative product stock and orders without items. An additional stretch query checks for order total mismatches.

### Python Fundamentals

Added `python_basics/` with practice scripts covering dictionaries, functions and conditionals. These demonstrate Python syntax, safe dictionary access, reusable functions and conditional logic.

### Profile Validator

Added `src/profile_validator.py`, a Python implementation of the Week 2 TypeScript profile validator. It safely handles missing settings and notification preferences using dictionary `.get()` and fallback values.

Tested with three users, producing the expected results:

- Brian: `True`
- Alex: `False`
- Jordan: `False`
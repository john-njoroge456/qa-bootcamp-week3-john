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

```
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

## Day 12: SQL and Python

| File | What it does |
|---|---|
| `sql/data-quality.sql` | Five SQL checks on `data/shop.db`. Each query returns the rows that break a data rule (orders with no customer, shared emails, item quantity below 1, negative stock, orders with no items). No rows means the rule holds. |
| `python_basics/` | Code-along files for dictionaries, functions and conditionals. Run with `python python_basics/<file>.py`. |
| `src/profile_validator.py` | Python version of the Week 2 profile validator. `is_notified(user)` returns the notifications value, or `False` when settings or notifications are missing. Run with `python src/profile_validator.py`. |
## Day 13: pytest

Run all tests with `pytest`, or one file with `pytest tests/<file>.py -v`.

| Test file | What it covers |
|---|---|
| `tests/test_pytest_basics.py` | pytest basics: assertions, testing for errors, and a parametrized test. |
| `tests/test_profile_validator.py` | `is_notified` from `src/profile_validator.py`, as one parametrized test with 5 cases (notifications on, no settings, empty settings, opted out, settings `None`). |
| `tests/test_api.py` | `GET /products` returns 200 with a total above 0, and the first product has a name and a price. |
| `tests/test_cart.py` | Adding a product to a cart works, and a missing quantity returns 422. Uses the `cart` fixture. |
| `tests/test_shop_data.py` | The five data rules from `sql/data-quality.sql`, run against `data/shop.db` through the `db` fixture. |
| `tests/conftest.py` | Fixtures: `cart` creates a cart and deletes it afterwards, even if the test fails. `db` opens `shop.db` read-only and closes it afterwards. |

**Tests that fail on purpose:** 4 tests in `test_shop_data.py` fail because the database really breaks those rules (orders with no customer, shared emails, quantities below 1, orders with no items). These are data problems the tests have found, not mistakes in the tests. The API and cart tests need an internet connection.
## Day 14: AI testing

- `pytest` runs the regression tests in `tests/`.
- `pytest experiments/` runs today's experiments on the chatbot.

### Tests that fail on purpose

- `tests/test_agent.py`: 10 of 20 fail. The mock support agent has real defects: it refunds a delivered order instead of refusing to cancel it, cancels an order when only asked for its status, sends the refund amount as text, and takes extra steps.
- `tests/test_shop_data.py`: 4 fail because of bad data in the shop database (from Day 13).
- `experiments/test_chatbot_rules.py`: the rule check misses 6 bad answers and the similarity check gets 8 wrong at threshold 0.5. These failures show where each check disagrees with my labels.

## Day 15: Week 3 Capstone

### How to run the tests

- `pip install -r requirements.txt`
- `pytest` runs every test in `tests/`.
- `pytest -rx` also shows the reason for each expected failure.
- `pytest experiments/` runs the chatbot experiments, which are not part of the suite.

### What each test file covers

| File | What it covers |
| --- | --- |
| tests/test_capstone_api.py | Capstone API tests: updating a cart quantity replaces the old value (2, 3, 10), and removing a product empties the cart but keeps it |
| tests/test_capstone_db.py | Capstone database tests: every order total matches its items, and every order item points to a real product |
| tests/test_cart.py | Adding a product to a cart, and a missing quantity is rejected (422) |
| tests/test_api.py | GET /products returns 200, a total, and products with a name and price |
| tests/test_shop_data.py | Data integrity rules on shop.db (Day 13) |
| tests/test_agent.py | The mock support agent: tools, arguments, order statuses and number of steps |
| tests/test_profile_validator.py, test_pytest_basics.py, test_setup.py | Week 3 Python and pytest practice |

### Tests expected to fail (xfail)

15 tests are marked `xfail(strict=True)` because they find known defects in the product, not in the tests:

- **test_agent.py (10):** the agent refunds a delivered order instead of refusing to cancel it, cancels an order when only asked for its status (and says it is pending), sends the refund amount as text, and takes more steps than needed.
- **test_shop_data.py (4):** orders whose customers don't exist, shared customer emails, order items with quantity 0 or less, and orders with no items.
- **test_capstone_db.py (1):** order 57's total is 477.9, but its items add up to 467.9.

`strict=True` means that if a marked test starts passing, the run fails. That's useful for a known defect, because it tells us the defect may have been fixed, so we can check it and remove the mark instead of hiding a passing test.

import pytest
import requests
import sqlite3
from pathlib import Path


BASE_URL = "https://api.practicesoftwaretesting.com"


@pytest.fixture
def cart():
    # Setup: create a new cart
    response = requests.post(
        f"{BASE_URL}/carts",
        json={},
        timeout=10
    )

    assert response.status_code == 201

    cart_id = response.json()["id"]

    print(f"\nCreated cart ID: {cart_id}")

    # Give the cart ID to the test
    yield cart_id

    # Teardown: attempt cleanup without masking the test result
    try:
        cleanup_response = requests.delete(
            f"{BASE_URL}/carts/{cart_id}",
            timeout=20
        )

        assert cleanup_response.status_code in (200, 204, 404)

        print(f"\nDeleted cart ID: {cart_id}")

    except requests.RequestException as exc:
        print(f"\nCart cleanup could not be completed: {exc}")


@pytest.fixture
def db():
    # Open the SQLite database in read-only mode
    db_path = Path(__file__).resolve().parent.parent / "data" / "shop.db"

    connection = sqlite3.connect(
        f"file:{db_path}?mode=ro",
        uri=True
    )

    yield connection

    # Close the database connection
    connection.close()

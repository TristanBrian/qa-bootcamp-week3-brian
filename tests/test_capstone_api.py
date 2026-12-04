
"""Area A - Toolshop API. Expected results sourced from the OpenAPI spec."""

import pytest
import requests

BASE = "https://api.practicesoftwaretesting.com"
EMAIL = "customer@practicesoftwaretesting.com"
PASSWORD = "welcome01"
PRODUCT = "__PRODUCT_ID__"
TIMEOUT = 10


@pytest.fixture(scope="session")
def auth():
    response = requests.post(
        f"{BASE}/users/login",
        json={"email": EMAIL, "password": PASSWORD},
        timeout=TIMEOUT,
    )
    response.raise_for_status()

    return {
        "Authorization": f"Bearer {response.json()['access_token']}",
        "Content-Type": "application/json",
    }


@pytest.fixture
def cart(auth):
    """Create an independent cart and clean it up after the test."""
    response = requests.post(
        f"{BASE}/carts",
        headers=auth,
        timeout=TIMEOUT,
    )
    response.raise_for_status()

    cart_id = response.json()["id"]

    try:
        yield cart_id
    finally:
        requests.delete(
            f"{BASE}/carts/{cart_id}",
            headers=auth,
            timeout=TIMEOUT,
        )


@pytest.fixture(scope="session")
def valid_product_id():
    response = requests.get(
        f"{BASE}/products?page=1",
        timeout=TIMEOUT,
    )
    response.raise_for_status()

    data = response.json()
    items = data.get("data") or data

    return items[0]["id"]


CASES = [
    pytest.param(
        {"quantity": 1},
        422,
        id="missing-product_id",
        marks=pytest.mark.xfail(
            strict=True,
            reason=(
                "DEFECT-F3: missing product_id returns 302 redirect "
                "instead of documented 422. See failure table F3."
            ),
        ),
    ),
    pytest.param(
        {"product_id": PRODUCT},
        422,
        id="missing-quantity",
        marks=pytest.mark.xfail(
            strict=True,
            reason=(
                "DEFECT-F3: missing quantity returns 302 redirect "
                "instead of documented 422. See failure table F3."
            ),
        ),
    ),
    pytest.param(
        {"product_id": PRODUCT, "quantity": "1"},
        422,
        id="quantity-wrong-type",
        marks=pytest.mark.xfail(
            strict=True,
            reason=(
                "DEFECT-F4: quantity as string is accepted with 200 "
                "and item added to cart. Spec defines quantity as integer. "
                "See failure table F4."
            ),
        ),
    ),
    pytest.param(
        {"product_id": PRODUCT, "quantity": 1},
        200,
        id="valid-body",
    ),
]


@pytest.mark.parametrize("body, expected_status", CASES)
def test_invalid_body_rejected(
    cart, auth, valid_product_id, body, expected_status
):
    payload = {
        key: valid_product_id if value == PRODUCT else value
        for key, value in body.items()
    }

    response = requests.post(
        f"{BASE}/carts/{cart}",
        headers=auth,
        json=payload,
        timeout=TIMEOUT,
    )

    assert response.status_code == expected_status, (
        f"POST /carts/{{id}} with {body!r}: "
        f"expected {expected_status} per spec, "
        f"got {response.status_code}. "
        f"Response body: {response.text[:200]}"
    )


def test_delete_removes_cart(auth):
    """Verify deletion using the documented DELETE and GET responses."""
    create = requests.post(
        f"{BASE}/carts",
        headers=auth,
        timeout=TIMEOUT,
    )
    create.raise_for_status()

    cart_id = create.json()["id"]
    delete_succeeded = False

    try:
        delete = requests.delete(
            f"{BASE}/carts/{cart_id}",
            headers=auth,
            timeout=TIMEOUT,
        )

        assert delete.status_code == 204, (
            f"DELETE /carts/{{id}}: spec documents 204, "
            f"got {delete.status_code}"
        )

        delete_succeeded = True

        follow_up = requests.get(
            f"{BASE}/carts/{cart_id}",
            headers=auth,
            timeout=TIMEOUT,
        )

        assert follow_up.status_code == 404, (
            f"GET deleted cart: spec documents 404, "
            f"got {follow_up.status_code}. "
            "Delete reports success but resource is still retrievable."
        )

    finally:
        # Attempt cleanup if the DELETE operation did not succeed.
        if not delete_succeeded:
            requests.delete(
                f"{BASE}/carts/{cart_id}",
                headers=auth,
                timeout=TIMEOUT,
            )

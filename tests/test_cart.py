import requests


BASE_URL = "https://api.practicesoftwaretesting.com"


def get_product_id():
    response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    assert response.status_code == 200

    products = response.json()["data"]
    assert len(products) > 0

    return products[0]["id"]


def test_adding_product_to_cart_works(cart):
    product_id = get_product_id()

    add_response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id,
            "quantity": 2
        },
        timeout=10
    )

    print("Cart ID for cleanup verification:", cart)

    # Intentionally incorrect: actual API response is 200
    assert add_response.status_code == 200

    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert add_response.status_code == 200

    cart_items = cart_response.json()["cart_items"]

    assert any(
        item["product_id"] == product_id
        and item["quantity"] == 2
        for item in cart_items
    )


def test_missing_quantity_is_rejected(cart):
    product_id = get_product_id()

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id
        },
        headers={
            "Accept": "application/json"
        },
        timeout=10
    )

    print("Response status:", response.status_code)
    print("Response body:", response.text)

    assert response.status_code == 422

    error_message = response.json()["message"].lower()
    assert "quantity" in error_message
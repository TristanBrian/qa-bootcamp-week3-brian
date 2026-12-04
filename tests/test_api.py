import requests


BASE_URL = "https://api.practicesoftwaretesting.com"


def test_products_returns_200_and_positive_total():
    response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data["total"], (int, float))
    assert data["total"] > 0


def test_first_product_has_name_and_price():
    response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()
    products = data["data"]

    assert len(products) > 0

    first_product = products[0]

    assert first_product.get("name")
    assert "price" in first_product

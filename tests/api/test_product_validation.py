import requests


BASE_URL = "http://127.0.0.1:8000"


def test_create_product_rejects_zero_price():
    payload = {
        "name": "Invalid Price Product",
        "description": "Negative API test",
        "price": 0,
        "stock_quantity": 5,
    }

    response = requests.post(
        f"{BASE_URL}/api/products/", json=payload, timeout=10
    )

    assert response.status_code == 422


def test_create_product_rejects_missing_name():
    payload = {
        "price": 25.00,
        "stock_quantity": 5,
    }

    response = requests.post(
        f"{BASE_URL}/api/products/", json=payload, timeout=10
    )

    assert response.status_code == 422


def test_create_product_rejects_negative_stock():
    payload = {
        "name": "Invalid Stock Product",
        "description": "Negative API test",
        "price": 25.00,
        "stock_quantity": -1,
    }

    response = requests.post(
        f"{BASE_URL}/api/products/", json=payload, timeout=10
    )

    assert response.status_code == 422


def test_create_product_accepts_zero_stock(product_factory):
    payload = {
        "name": "Zero Stock Product",
        "description": "Boundary API test",
        "price": 25.00,
        "stock_quantity": 0,
    }

    response = product_factory(payload)

    assert response.status_code == 201

    product = response.json()

    assert product["stock_quantity"] == 0


def test_create_product_rejects_missing_price():
    payload = {
        "name": "Missing Price Product",
        "stock_quantity": 5,
    }

    response = requests.post(
        f"{BASE_URL}/api/products/", json=payload, timeout=10
    )

    assert response.status_code == 422


def test_create_product_accepts_maximum_name_length(product_factory):
    payload = {
        "name": "A" * 150,
        "description": "Maximum allowed product name length",
        "price": "99999999.99",
        "stock_quantity": 1,
    }

    response = product_factory(payload)

    assert response.status_code == 201
    assert response.json()["name"] == payload["name"]
    assert response.json()["price"] == "99999999.99"


def test_create_product_rejects_name_over_maximum_length():
    payload = {
        "name": "A" * 151,
        "description": "Name exceeds the 150-character limit",
        "price": "25.00",
        "stock_quantity": 1,
    }

    response = requests.post(
        f"{BASE_URL}/api/products/", json=payload, timeout=10
    )

    assert response.status_code == 422


def test_create_product_rejects_excess_decimal_places():
    payload = {
        "name": "Excess Decimal Precision Product",
        "description": "Price has three decimal places",
        "price": "12.345",
        "stock_quantity": 1,
    }

    response = requests.post(
        f"{BASE_URL}/api/products/", json=payload, timeout=10
    )

    assert response.status_code == 422


def test_create_product_rejects_malformed_json():
    response = requests.post(
        f"{BASE_URL}/api/products/",
        data='{"name": "Malformed JSON"',
        headers={"Content-Type": "application/json"},
        timeout=10,
    )

    assert response.status_code == 422

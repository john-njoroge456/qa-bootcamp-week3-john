import pytest
import requests
import sqlite3

BASE_URL = "https://api.practicesoftwaretesting.com"


@pytest.fixture
def cart():
    response = requests.post(f"{BASE_URL}/carts", timeout=10)
    assert response.status_code == 201
    cart_id = response.json()["id"]

    yield cart_id

    requests.delete(f"{BASE_URL}/carts/{cart_id}", timeout=10)


@pytest.fixture
def db():
    conn = sqlite3.connect("file:data/shop.db?mode=ro", uri=True)
    yield conn
    conn.close()

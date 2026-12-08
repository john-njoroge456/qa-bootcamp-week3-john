import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"
HEADERS = {"Accept": "application/json"}


def first_product_id():
    request = requests.get(f"{BASE_URL}/products", headers=HEADERS, timeout=10)
    assert request.status_code == 200
    return request.json()["data"][0]["id"]


def add_product(cart_id, product_id, quantity):
    body = {"product_id": product_id, "quantity": quantity}
    request = requests.post(f"{BASE_URL}/carts/{cart_id}",
                            json=body, headers=HEADERS, timeout=10)
    assert request.status_code == 200


def get_cart(cart_id):
    return requests.get(f"{BASE_URL}/carts/{cart_id}", headers=HEADERS, timeout=10)


@pytest.mark.parametrize("new_quantity", [2, 3, 10])
def test_update_quantity_replaces_old_value(cart, new_quantity):
    product_id = first_product_id()
    add_product(cart, product_id, 1)

    body = {"product_id": product_id, "quantity": new_quantity}
    request = requests.put(f"{BASE_URL}/carts/{cart}/product/quantity",
                           json=body, headers=HEADERS, timeout=10)
    assert request.status_code == 200

    # print("PUT response:", request.json())

    # assert request.json()["success"] is True

    items = get_cart(cart).json()["cart_items"]
    assert len(items) == 1
    assert items[0]["quantity"] == new_quantity


def test_delete_product_removes_it_but_keeps_cart(cart):
    product_id = first_product_id()
    add_product(cart, product_id, 1)

    request = requests.delete(
        f"{BASE_URL}/carts/{cart}/product/{product_id}", headers=HEADERS, timeout=10)
    assert request.status_code == 204

    cart_request = get_cart(cart)
    assert cart_request.status_code == 200
    assert len(cart_request.json()["cart_items"]) == 0


def test_adding_product_without_quantity_is_rejected(cart):
    # Expected 422 from the API docs for POST /carts/{id} (validation error)
    product_id = first_product_id()
    body = {"product_id": product_id}
    request = requests.post(f"{BASE_URL}/carts/{cart}",
                            json=body, headers=HEADERS, timeout=10)
    assert request.status_code == 422, f"Expected 422 for a missing quantity, got {request.status_code}"

    items = get_cart(cart).json()["cart_items"]
    assert len(
        items) == 0, f"Cart should stay empty after a rejected add, but has {items}"

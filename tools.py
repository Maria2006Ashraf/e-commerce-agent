import requests

API_ROOT = "http://127.0.0.1:8000"

def _call_api(method, path, with_details=False, **kwargs):
    """بينفذ أي request ويرجع JSON، أو dict فيه الخطأ لو فشل."""
    try:
        resp = requests.request(method, f"{API_ROOT}{path}", **kwargs)
        resp.raise_for_status()
        return resp.json()

    except requests.exceptions.RequestException as exc:
        result = {"error": str(exc)}

        if with_details:
            failed = getattr(exc, "response", None)
            result["details"] = failed.text if failed is not None else str(exc)

        return result


def list_categories():
    return _call_api("GET", "/categories")


def search_products(product):
    return _call_api("GET", "/products", params={"search": product})


def get_product_details(product_id):
    return _call_api("GET", f"/products/{product_id}")


def get_customer_cart(customer_name):
    return _call_api("GET", f"/cart/{customer_name}")


def add_item_to_cart(customer_name, product_id, quantity):
    payload = {
        "customer_name": customer_name,
        "product_id": product_id,
        "quantity": quantity,
    }
    return _call_api("POST", "/cart/items", json=payload)


def remove_cart_item(item_id):
    return _call_api("DELETE", f"/cart/items/{item_id}")


def clear_customer_cart(customer_name):
    return _call_api("DELETE", f"/cart/clear/{customer_name}")


def checkout_cart(customer_name, customer_phone=None):
    payload = {
        "customer_name": customer_name,
        "customer_phone": customer_phone,
    }
    return _call_api("POST", "/orders/checkout", with_details=True, json=payload)


def track_order(order_id):
    return _call_api("GET", f"/orders/{order_id}")


def cancel_order(order_id):
    return _call_api("PUT", f"/orders/{order_id}/cancel")
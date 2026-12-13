import pytest
from shop import *


def test_calc_price():
    assert calc_price(10, 3) == 30.0


def test_calc_price_rounds():
    assert calc_price(2.345, 2) == 4.69


def test_calc_price_negative_price():
    with pytest.raises(ValueError):
        calc_price(-1, 1)


def test_calc_price_bad_quantity():
    with pytest.raises(ValueError):
        calc_price(10, 0)


# ---------- apply_discount ----------

def test_apply_discount():
    assert apply_discount(100, 50) == 50.0


def test_apply_discount_zero():
    assert apply_discount(100, 0) == 100.0


def test_apply_discount_negative_total():
    with pytest.raises(ValueError):
        apply_discount(-1, 10)


def test_apply_discount_bad_percent():
    with pytest.raises(ValueError):
        apply_discount(100, 150)


# ---------- is_valid_email ----------

def test_valid_email():
    assert is_valid_email("user@example.com") is True


@pytest.mark.parametrize("email", ["", "no-at.com", "a@b", "a b@c.com"])
def test_invalid_email(email):
    assert is_valid_email(email) is False


# ---------- Cart ----------

def test_cart_add():
    cart = Cart()
    cart.add("apple", 3)
    assert cart.items == {"apple": 3}


def test_cart_add_accumulates():
    cart = Cart()
    cart.add("apple", 2)
    cart.add("apple", 3)
    assert cart.items["apple"] == 5


def test_cart_add_empty_name():
    cart = Cart()
    with pytest.raises(ValueError):
        cart.add("")


def test_cart_remove():
    cart = Cart()
    cart.add("apple", 5)
    cart.remove("apple", 2)
    assert cart.items["apple"] == 3


def test_cart_remove_missing():
    cart = Cart()
    with pytest.raises(KeyError):
        cart.remove("apple")


def test_cart_remove_too_much():
    cart = Cart()
    cart.add("apple", 2)
    with pytest.raises(ValueError):
        cart.remove("apple", 5)


def test_cart_total_and_empty():
    cart = Cart()
    assert cart.is_empty() is True
    cart.add("apple", 2)
    cart.add("banana", 3)
    assert cart.total_items() == 5
    assert cart.is_empty() is False
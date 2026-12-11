import products
import pytest
import store


def make_store():
    return store.Store([products.Product("A", price=10, quantity=5)])


def test_order_too_large_changes_nothing():
    shop = make_store()
    item = shop.products[0]
    with pytest.raises(ValueError):
        shop.order([(item, 6)])
    assert item.get_quantity() == 5


def test_sold_out_product_is_inactive_and_hidden():
    shop = make_store()
    item = shop.products[0]
    shop.order([(item, 5)])
    assert not item.is_active()
    assert shop.get_all_products() == []
    with pytest.raises(products.InactiveProductError):
        shop.order([(item, 1)])


def test_same_product_twice_is_checked_together():
    shop = make_store()
    item = shop.products[0]
    with pytest.raises(ValueError):
        shop.order([(item, 3), (item, 3)])
    assert item.get_quantity() == 5


@pytest.mark.parametrize(
    "name, price, quantity",
    [
        ("", 10, 1),
        ("   ", 10, 1),
        ("A", -1, 1),
        ("A", 10, -1),
    ],
)
def test_invalid_product_parameters(name, price, quantity):
    with pytest.raises(ValueError):
        products.Product(name, price, quantity)


def test_product_with_zero_quantity_is_inactive():
    assert not products.Product("A", 10, 0).is_active()

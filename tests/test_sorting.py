import pytest


@pytest.mark.parametrize("option,reverse", [("az", False), ("za", True)])
def test_sort_by_name(inventory_page, option, reverse):
    inventory_page.sort_by(option)
    names = inventory_page.item_names()
    assert names == sorted(names, reverse=reverse)


@pytest.mark.parametrize("option,reverse", [("lohi", False), ("hilo", True)])
def test_sort_by_price(inventory_page, option, reverse):
    inventory_page.sort_by(option)
    prices = inventory_page.item_prices()
    assert prices == sorted(prices, reverse=reverse)
from playwright.sync_api import expect


def test_add_item_updates_badge(inventory_page):
    inventory_page.add_to_cart("sauce-labs-backpack")
    expect(inventory_page.cart_badge).to_have_text("1")


def test_cart_contains_added_items(inventory_page, cart_page):
    inventory_page.add_to_cart("sauce-labs-backpack")
    inventory_page.add_to_cart("sauce-labs-bike-light")
    inventory_page.open_cart()
    expect(cart_page.items).to_have_count(2)
    expect(cart_page.names.first).to_have_text("Sauce Labs Backpack")


def test_remove_item_clears_badge(inventory_page):
    inventory_page.add_to_cart("sauce-labs-backpack")
    inventory_page.remove_from_cart("sauce-labs-backpack")
    expect(inventory_page.cart_badge).to_have_count(0)
import pytest
from playwright.sync_api import Page

import config
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page).load()


@pytest.fixture
def inventory_page(page: Page, login_page: LoginPage) -> InventoryPage:
    """Logged-in inventory page."""
    login_page.login(config.USERNAME, config.PASSWORD)
    return InventoryPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    return CheckoutPage(page)
from playwright.sync_api import Page
from pages.base_page import BasePage


class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.title = page.locator("[data-test=title]")
        self.items = page.locator("[data-test=inventory-item]")
        self.names = page.locator("[data-test=inventory-item-name]")
        self.prices = page.locator("[data-test=inventory-item-price]")
        self.sort = page.locator("[data-test=product-sort-container]")
        self.cart_badge = page.locator("[data-test=shopping-cart-badge]")
        self.cart_link = page.locator("[data-test=shopping-cart-link]")

    def add_to_cart(self, slug: str):
        self.page.locator(f"[data-test=add-to-cart-{slug}]").click()

    def remove_from_cart(self, slug: str):
        self.page.locator(f"[data-test=remove-{slug}]").click()

    def sort_by(self, value: str):
        self.sort.select_option(value)

    def item_names(self) -> list[str]:
        return self.names.all_inner_texts()

    def item_prices(self) -> list[float]:
        return [float(t.replace("$", "")) for t in self.prices.all_inner_texts()]

    def open_cart(self):
        self.cart_link.click()
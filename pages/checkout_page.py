from playwright.sync_api import Page
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.first_name = page.locator("[data-test=firstName]")
        self.last_name = page.locator("[data-test=lastName]")
        self.postal_code = page.locator("[data-test=postalCode]")
        self.continue_btn = page.locator("[data-test=continue]")
        self.finish_btn = page.locator("[data-test=finish]")
        self.error = page.locator("[data-test=error]")
        self.complete_header = page.locator("[data-test=complete-header]")

    def fill_info(self, first: str, last: str, postal: str):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)
        self.continue_btn.click()

    def finish(self):
        self.finish_btn.click()
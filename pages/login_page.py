from playwright.sync_api import Page
from pages.base_page import BasePage
import config


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username = page.locator("[data-test=username]")
        self.password = page.locator("[data-test=password]")
        self.submit = page.locator("[data-test=login-button]")
        self.error = page.locator("[data-test=error]")

    def load(self):
        self.open(config.BASE_URL)
        return self

    def login(self, user: str, password: str):
        self.username.fill(user)
        self.password.fill(password)
        self.submit.click()
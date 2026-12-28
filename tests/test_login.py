import pytest
from playwright.sync_api import expect
import config


@pytest.mark.smoke
def test_login_success(login_page, page):
    login_page.login(config.USERNAME, config.PASSWORD)
    expect(page).to_have_url(f"{config.BASE_URL}/inventory.html")


def test_login_wrong_password(login_page):
    login_page.login(config.USERNAME, "wrong")
    expect(login_page.error).to_contain_text("do not match")


def test_login_locked_out_user(login_page):
    login_page.login(config.LOCKED_USER, config.PASSWORD)
    expect(login_page.error).to_contain_text("locked out")


def test_login_empty_username(login_page):
    login_page.login("", "")
    expect(login_page.error).to_contain_text("Username is required")
"""Login checks for Sauce Demo. These are the public test accounts shown on the login page."""
import re

import pytest
from playwright.sync_api import Page, expect

PASSWORD = "secret_sauce"


def log_in(page: Page, site_url: str, username: str, password: str) -> None:
    page.goto(site_url)
    page.locator("[data-test=username]").fill(username)
    page.locator("[data-test=password]").fill(password)
    page.locator("[data-test=login-button]").click()


def test_standard_user_logs_in(page: Page, site_url: str):
    log_in(page, site_url, "standard_user", PASSWORD)

    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(page.locator(".inventory_item")).to_have_count(6)


@pytest.mark.parametrize(
    "username, password, message",
    [
        (
            "locked_out_user",
            PASSWORD,
            "Epic sadface: Sorry, this user has been locked out.",
        ),
        (
            "standard_user",
            "wrong_password",
            "Epic sadface: Username and password do not match any user in this service",
        ),
    ],
    ids=["locked_out_user", "wrong_password"],
)
def test_login_is_refused(page: Page, site_url: str, username, password, message):
    log_in(page, site_url, username, password)

    expect(page.locator("[data-test=error]")).to_have_text(message)
    expect(page).not_to_have_url(re.compile(r"/inventory\.html"))
    expect(page.locator(".inventory_item")).to_have_count(0)

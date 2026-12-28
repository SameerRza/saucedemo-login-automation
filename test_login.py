import re

from playwright.sync_api import Page, expect


def test_valid_login(page: Page) -> None:
    # Open the Sauce Demo login page.
    page.goto("https://www.saucedemo.com/")

    # Enter valid credentials and submit the login form.
    page.locator('[data-test="username"]').fill("standard_user")
    page.locator('[data-test="password"]').fill("secret_sauce")
    page.locator('[data-test="login-button"]').click()

    # Confirm the inventory page opened and shows its heading.
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(page.locator('[data-test="title"]')).to_have_text("Products")


def test_locked_out_user(page: Page) -> None:
    # Open the Sauce Demo login page.
    page.goto("https://www.saucedemo.com/")

    # Enter the locked-out user's credentials and submit the form.
    page.locator('[data-test="username"]').fill("locked_out_user")
    page.locator('[data-test="password"]').fill("secret_sauce")
    page.locator('[data-test="login-button"]').click()

    # Confirm the page displays the locked-out error message.
    expect(page.locator('[data-test="error"]')).to_contain_text(
        "Epic sadface: Sorry, this user has been locked out."
    )


def test_wrong_password(page: Page) -> None:
    # Open the Sauce Demo login page.
    page.goto("https://www.saucedemo.com/")

    # Enter a valid username with an incorrect password and submit the form.
    page.locator('[data-test="username"]').fill("standard_user")
    page.locator('[data-test="password"]').fill("wrong_password")
    page.locator('[data-test="login-button"]').click()

    # Confirm the page displays the invalid-credentials error message.
    expect(page.locator('[data-test="error"]')).to_contain_text(
        "Epic sadface: Username and password do not match any user in this service"
    )
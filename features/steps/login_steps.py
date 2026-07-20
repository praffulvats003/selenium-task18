"""
login_steps.py
BDD Step Definitions for Zenclass Login and Logout feature.
Maps Gherkin steps to Selenium actions using POM classes.
"""

import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from behave import given, when, then
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


VALID_USERNAME   = "YOUR_EMAIL@gmail.com"   # Replace with your Zenclass email
VALID_PASSWORD   = "YOUR_PASSWORD"          # Replace with your Zenclass password
INVALID_USERNAME = "invaliduser@test.com"
INVALID_PASSWORD = "WrongPassword@123"


@given("the user is on the Zenclass login page")
def step_open_login_page(context):
    context.login_page     = LoginPage(context.driver)
    context.dashboard_page = DashboardPage(context.driver)
    context.login_page.open()


@then("the username input box should be visible")
def step_username_visible(context):
    assert context.login_page.is_username_visible(), (
        "Username input box is not visible."
    )


@then("the password input box should be visible")
def step_password_visible(context):
    assert context.login_page.is_password_visible(), (
        "Password input box is not visible."
    )


@then("the login button should be visible")
def step_login_button_visible(context):
    assert context.login_page.is_login_button_visible(), (
        "Login button is not visible."
    )


@when("the user enters valid username and password")
def step_enter_valid_credentials(context):
    context.login_page.enter_username(VALID_USERNAME)
    context.login_page.enter_password(VALID_PASSWORD)


@when("the user enters invalid username and password")
def step_enter_invalid_credentials(context):
    context.login_page.enter_username(INVALID_USERNAME)
    context.login_page.enter_password(INVALID_PASSWORD)


@when("the user enters valid username and invalid password")
def step_enter_valid_user_invalid_pass(context):
    context.login_page.enter_username(VALID_USERNAME)
    context.login_page.enter_password(INVALID_PASSWORD)


@when("the user enters valid username only")
def step_enter_username_only(context):
    context.login_page.enter_username(VALID_USERNAME)


@when("the user clicks the login button")
def step_click_login(context):
    context.login_page.click_login()


@when("the user clicks the logout button")
def step_click_logout(context):
    context.dashboard_page.logout()


@then("the dashboard should be loaded successfully")
def step_dashboard_loaded(context):
    assert context.dashboard_page.is_dashboard_loaded(), (
        "Dashboard did not load after valid login."
    )


@then("the user should be redirected to the login page")
def step_redirected_to_login(context):
    assert context.dashboard_page.is_logged_out(), (
        "Logout failed — not redirected to login page."
    )


@then("an error message should be displayed")
def step_error_displayed(context):
    assert context.login_page.is_error_visible(), (
        "No error message shown for invalid credentials."
    )


@then("the user should remain on the login page")
def step_remain_on_login(context):
    current_url = context.driver.current_url
    assert "login" in current_url, (
        f"Navigated away from login page. URL: '{current_url}'"
    )

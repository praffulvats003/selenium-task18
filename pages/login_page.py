"""
login_page.py
Page Object Model for the Zenclass Login Page.
URL: https://www.zenclass.in/login
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class LoginPage(BasePage):

    URL = "https://www.zenclass.in/login"

    USERNAME_INPUT = (By.XPATH, "//*[@id=':r1:']")
    PASSWORD_INPUT = (By.XPATH, "//*[@id=':r2:']")
    LOGIN_BUTTON   = (
        By.XPATH,
        "//*[@id='root']/div[2]/div/div/div[2]/div/div/div[3]/div/div/form/div[4]/button"
    )
    ERROR_MESSAGE  = (
        By.XPATH,
        "//*[contains(text(),'Incorrect') or contains(text(),'Invalid') or contains(text(),'incorrect')]"
    )

    def open(self):
        self.driver.get(self.URL)

    def enter_username(self, username):
        self.type(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        self.type(self.PASSWORD_INPUT, password)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def is_username_visible(self):
        return self.is_visible(self.USERNAME_INPUT)

    def is_password_visible(self):
        return self.is_visible(self.PASSWORD_INPUT)

    def is_login_button_visible(self):
        return self.is_visible(self.LOGIN_BUTTON)

    def is_error_visible(self):
        return self.is_visible(self.ERROR_MESSAGE, timeout=8)

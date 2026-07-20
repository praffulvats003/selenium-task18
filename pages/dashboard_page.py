"""
dashboard_page.py
Page Object Model for the Zenclass Dashboard Page.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class DashboardPage(BasePage):

    DASHBOARD_ELEMENT = (
        By.XPATH,
        "//p[contains(text(),'Welcome')]"
    )
    PROFILE_BUTTON = (
        By.ID,
        "profile-click-icon"
    )
    LOGOUT_BUTTON = (
        By.XPATH,
        "//div[@class='user-avatar-menu' and contains(text(),'Log out')]"
    )

    def is_dashboard_loaded(self):
        return self.is_visible(self.DASHBOARD_ELEMENT, timeout=15)

    def logout(self):
        profile = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.PROFILE_BUTTON)
        )
        self.driver.execute_script("arguments[0].click();", profile)

        logout = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.LOGOUT_BUTTON)
        )
        self.driver.execute_script("arguments[0].click();", logout)

    def is_logged_out(self):
        WebDriverWait(self.driver, 15).until(
            EC.url_contains("login")
        )
        return "login" in self.get_current_url()

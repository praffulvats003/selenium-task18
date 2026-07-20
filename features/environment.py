"""
environment.py
Behave hooks — runs before/after each scenario to set up and tear down the browser.
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def before_scenario(context, scenario):
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")

    context.driver = webdriver.Chrome(options=chrome_options)
    context.driver.implicitly_wait(10)


def after_scenario(context, scenario):
    context.driver.quit()

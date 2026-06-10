from pages.login_page import LoginPage
from utils.config import ADMIN_USERNAME, ADMIN_PASSWORD
from selenium.webdriver.common.by import By
import time


def test_valid_login(driver):
    login = LoginPage(driver)

    login.enter_email(ADMIN_USERNAME)
    login.enter_password(ADMIN_PASSWORD)
    login.click_login()

    time.sleep(4)  # temporary wait (we will replace later)

    # safer validation (change selector if needed)
    assert "duty-management" in driver.current_url.lower()
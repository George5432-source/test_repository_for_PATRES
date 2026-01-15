from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


def test_login_with_valid_credentials():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()

    try:
        driver.get("https://www.saucedemo.com/")


        username_input = driver.find_element(By.ID, "user-name")
        password_input = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.ID, "login-button")


        username_input.send_keys("standard_user")
        password_input.send_keys("secret_sauce")


        login_button.click()

        time.sleep(2)

        assert "inventory" in driver.current_url, "Логин не выполнен"

    finally:
        driver.quit()

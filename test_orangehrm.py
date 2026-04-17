from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


URL = "https://opensource-demo.orangehrmlive.com/"
USERNAME = "Admin"
PASSWORD = "admin123"


def setup_driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get(URL)
    return driver


def test_login_success():
    driver = setup_driver()

    driver.find_element(By.NAME, "username").send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.TAG_NAME, "button").click()

    time.sleep(3)

    assert "dashboard" in driver.current_url.lower()

    print("Test 1 Passed")
    driver.quit()


def test_login_fail():
    driver = setup_driver()

    driver.find_element(By.NAME, "username").send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys("wrongpass")
    driver.find_element(By.TAG_NAME, "button").click()

    time.sleep(2)

    error = driver.find_element(By.CLASS_NAME, "oxd-alert-content-text").text
    assert "Invalid credentials" in error

    print("Test 2 Passed")
    driver.quit()


def test_dashboard_page():
    driver = setup_driver()

    driver.find_element(By.NAME, "username").send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.TAG_NAME, "button").click()

    time.sleep(3)

    header = driver.find_element(By.TAG_NAME, "h6").text
    assert "Dashboard" in header

    print("Test 3 Passed")
    driver.quit()


if __name__ == "__main__":
    test_login_success()
    test_login_fail()
    test_dashboard_page()

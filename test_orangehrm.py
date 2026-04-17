from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://opensource-demo.orangehrmlive.com/"
USERNAME = "Admin"
PASSWORD = "admin123"


def setup_driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get(URL)
    return driver


def login(driver, username, password):
    wait = WebDriverWait(driver, 10)

    username_input = wait.until(
        EC.presence_of_element_located((By.NAME, "username"))
    )
    username_input.send_keys(username)

    password_input = wait.until(
        EC.presence_of_element_located((By.NAME, "password"))
    )
    password_input.send_keys(password)

    login_button = wait.until(
        EC.element_to_be_clickable((By.TAG_NAME, "button"))
    )
    login_button.click()


def test_login_success():
    driver = setup_driver()
    wait = WebDriverWait(driver, 10)

    login(driver, USERNAME, PASSWORD)

    wait.until(EC.url_contains("dashboard"))
    assert "dashboard" in driver.current_url.lower()

    print("Test 1 Passed")
    driver.quit()


def test_login_fail():
    driver = setup_driver()
    wait = WebDriverWait(driver, 10)

    login(driver, USERNAME, "wrongpass")

    error = wait.until(
        EC.presence_of_element_located(
            (By.CLASS_NAME, "oxd-alert-content-text"))
    ).text

    assert "Invalid credentials" in error

    print("Test 2 Passed")
    driver.quit()


def test_dashboard_page():
    driver = setup_driver()
    wait = WebDriverWait(driver, 10)

    login(driver, USERNAME, PASSWORD)

    header = wait.until(
        EC.presence_of_element_located((By.TAG_NAME, "h6"))
    ).text

    assert "Dashboard" in header

    print("Test 3 Passed")
    driver.quit()


if __name__ == "__main__":
    test_login_success()
    test_login_fail()
    test_dashboard_page()

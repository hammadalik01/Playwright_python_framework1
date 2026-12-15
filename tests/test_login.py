import time
from pages.loginPage import LoginPage
from utilities.config_reader import ConfigReader

def test_valid_login(page):
    page.goto(ConfigReader.QA_URL)

    login = LoginPage(page)

    login.login(
        ConfigReader.USERNAME,
        ConfigReader.PASSWORD
    )

    # Wait for dashboard navigation
    page.wait_for_url("**/dashboard/index")

    # Assert dashboard URL
    assert "dashboard" in page.url.lower()

    time.sleep(20)



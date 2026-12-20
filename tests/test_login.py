import pytest
import allure
from pages.loginPage import LoginPage
from utilities.config_reader import ConfigReader
from utilities.logger import logger


@allure.title("Verify Successful Login")
@allure.description("Verify login with valid credentials.")
@pytest.mark.order(1)
def test_valid_login(page):

    logger.info("========== Login Test Started ==========")

    with allure.step("Open login page"):
        logger.info("Opening application login page")

        page.goto(ConfigReader.QA_URL)

        logger.info("Login page opened successfully")

    with allure.step("Enter valid credentials"):
        logger.info("Starting login process")

        login = LoginPage(page)

        login.login(
            ConfigReader.USERNAME,
            ConfigReader.PASSWORD
        )

        logger.info("Login actions completed")

    with allure.step("Verify dashboard navigation"):
        logger.info("Verifying dashboard navigation")

        page.wait_for_url("**/dashboard/index")

        assert "dashboard" in page.url.lower()

        logger.info("Dashboard navigation verified successfully")

    logger.info("========== Login Test Passed ==========")

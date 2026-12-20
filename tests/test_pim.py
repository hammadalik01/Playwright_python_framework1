import pytest
import allure
from pages.pimPage import PimPage
from testData.test_data import TestData
from utilities.logger import logger


@allure.title("Verify Successful Employee Creation")
@allure.description("Verify admin can successfully add a new employee.")
@pytest.mark.order(3)
def test_add_employee_successfully(logged_in_page):

    logger.info("========== PIM Test Started ==========")

    pim = PimPage(logged_in_page)

    with allure.step("Navigate to PIM"):
        logger.info("Navigating to PIM")

        pim.navigate_to_pim()

        logger.info("Successfully navigated to PIM")

    with allure.step("Click Add Employee"):
        logger.info("Clicking Add Employee")

        pim.click_on_add_employee()

        logger.info("Add Employee form opened")

    with allure.step("Enter employee details"):
        logger.info("Entering employee details")

        pim.add_employee(
            TestData.FIRST_NAME,
            TestData.Middle_NAME,
            TestData.LAST_NAME
        )

        logger.info("Employee details submitted successfully")

    with allure.step("Verify Personal Details page"):
        logger.info("Verifying Personal Details page")

        pim.verify_personal_details_page()

        logger.info("Personal Details page verified successfully")

    logger.info("========== PIM Test Passed ==========")
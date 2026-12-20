import pytest
import allure
from pages.dashboardPage import DashboardPage
from utilities.logger import logger

@allure.title("Verify Navigation to PIM")
@allure.description("Verify user can navigate from Dashboard to PIM.")
@pytest.mark.order(2)
def test_navigate_to_pim(logged_in_page):

    logger.info("========== Dashboard Test Started ==========")

    dashboard = DashboardPage(logged_in_page)

    with allure.step("Navigate to PIM"):
        logger.info("Navigating from Dashboard to PIM")

        dashboard.navigate_to_pim()

        logger.info("PIM navigation action completed")

    with allure.step("Verify PIM page navigation"):
        logger.info("Verifying PIM page URL")

        logged_in_page.wait_for_url(
            "**/web/index.php/pim/viewEmployeeList"
        )

        logger.info("PIM page navigation verified successfully")

    logger.info("========== Dashboard Test Passed ==========")
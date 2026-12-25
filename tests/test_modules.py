
import pytest
import allure

from pages.modulesPage import ModulesPage
from utilities.logger import logger


@allure.title("Verify Successful Leave Module Disable")
@allure.description(
    "Verify that an admin user can successfully disable the Leave Module."
)
@pytest.mark.order(23)
def test_disable_leave_module(logged_in_page):

    logger.info("Disabling Leave Module")

    modules_page = ModulesPage(logged_in_page)

    with allure.step("Navigate to Modules Configuration"):
        modules_page.navigate_to_modules_page()

    with allure.step("Disable Leave Module"):
        modules_page.disable_leave_module()

    logger.info("Leave Module disabled successfully")


@allure.title("Verify Successful Leave Module Enable")
@allure.description(
    "Verify that an admin user can successfully enable the Leave Module."
)
@pytest.mark.order(24)
def test_enable_leave_module(logged_in_page):

    logger.info("Enabling Leave Module")

    modules_page = ModulesPage(logged_in_page)

    with allure.step("Navigate to Modules Configuration"):
        modules_page.navigate_to_modules_page()

    with allure.step("Enable Leave Module"):
        modules_page.enable_leave_module()

    logger.info("Leave Module enabled successfully")

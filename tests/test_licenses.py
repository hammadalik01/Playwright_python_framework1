import pytest
import allure
from pages.licensesPage import LicensesPage
from testData.test_data import TestData
from utilities.logger import logger


@allure.title("Verify Successful License Creation")
@allure.description(
    "Verify that an admin user can successfully add a new license."
)
@pytest.mark.order(9)
def test_add_license_successfully(logged_in_page):

    logger.info("Creating new license")

    license_page = LicensesPage(logged_in_page)

    with allure.step("Navigate to Licenses page"):
        license_page.navigate_to_licenses_page()

    with allure.step("Add new License"):
        license_page.click_add_button()

        license_page.add_license(
            TestData.LICENSE_NAME
        )

        license_page.verify_success_message(TestData.SUCCESS_MESSAGE)

    logger.info("License created successfully")


@allure.title("Verify Successful License Update")
@allure.description(
    "Verify that an admin user can successfully edit an existing license."
)
@pytest.mark.order(10)
def test_edit_license_successfully(logged_in_page):

    logger.info("Updating license")

    license_page = LicensesPage(logged_in_page)

    with allure.step("Navigate to Licenses page"):
        license_page.navigate_to_licenses_page()

    with allure.step("Edit existing License"):
        license_page.edit_license(
            TestData.LICENSE_NAME,
            TestData.EDIT_LICENSE_NAME
        )

        license_page.verify_license_exists(TestData.EDIT_LICENSE_NAME)

    logger.info("License updated successfully")


@allure.title("Verify Successful License Deletion")
@allure.description(
    "Verify that an admin user can successfully delete a license."
)
@pytest.mark.order(11)
def test_delete_license_successfully(logged_in_page):

    logger.info("Deleting license")

    license_page = LicensesPage(logged_in_page)

    with allure.step("Navigate to Licenses page"):
        license_page.navigate_to_licenses_page()

    with allure.step("Delete existing License"):
        license_page.delete_license(
            TestData.EDIT_LICENSE_NAME
        )

        license_page.verify_success_message(TestData.SUCCESS_DELETE_MESSAGE)

    logger.info("License deleted successfully")

import pytest
import allure
from playwright.sync_api import expect
from pages.educationPage import EducationPage
from testData.test_data import TestData
from utilities.logger import logger

@allure.title("Verify Successful Education Creation")
@allure.description(
    "Verify that an admin user can successfully add a new education."
)
@pytest.mark.order(6)
def test_add_education_successfully(logged_in_page):

    logger.info("Creating new education")

    education = EducationPage(logged_in_page)

    with allure.step("Navigate to Education page"):
        education.navigate_to_education_page()
        education.verify_education_page()

    with allure.step("Add new Education"):
        education.click_add_button()
        education.add_education(TestData.EDUCATION_NAME)

        expect(education.get_success_message()).to_be_visible()
        expect(education.get_success_message()).to_contain_text(
            TestData.SUCCESS_MESSAGE
        )

    logger.info("Education created successfully")


@allure.title("Verify Successful Education Update")
@allure.description(
    "Verify that an admin user can successfully edit an existing education."
)
@pytest.mark.order(7)
def test_edit_education_successfully(logged_in_page):

    logger.info("Updating education")

    education = EducationPage(logged_in_page)

    with allure.step("Navigate to Education page"):
        education.navigate_to_education_page()
        education.verify_education_page()

    with allure.step("Edit existing Education"):
        education.edit_education(TestData.EDIT_EDUCATION_NAME)

        expect(education.get_success_message()).to_be_visible()
        expect(education.get_success_message()).to_contain_text(
            TestData.SUCCESS_UPDATE_MESSAGE
        )

    logger.info("Education updated successfully")


@allure.title("Verify Successful Education Deletion")
@allure.description(
    "Verify that an admin user can successfully delete education records."
)
@pytest.mark.order(8)
def test_delete_education_successfully(logged_in_page):

    logger.info("Deleting education records")

    education = EducationPage(logged_in_page)

    with allure.step("Navigate to Education page"):
        education.navigate_to_education_page()
        education.verify_education_page()

    with allure.step("Delete original education"):
        education.delete_education(TestData.EDUCATION_NAME)

        expect(education.get_success_message()).to_be_visible()
        expect(education.get_success_message()).to_contain_text(
            TestData.SUCCESS_DELETE_MESSAGE
        )

    with allure.step("Delete updated education"):
        education.delete_education(TestData.EDIT_EDUCATION_NAME)

        expect(education.get_success_message()).to_be_visible()
        expect(education.get_success_message()).to_contain_text(
            TestData.SUCCESS_DELETE_MESSAGE
        )

    logger.info("Education records deleted successfully")


import pytest
import allure
from pages.languagesPage import LanguagesPage
from testData.test_data import TestData
from utilities.logger import logger


@allure.title("Verify Required Language Field Validation")
@allure.description(
    "Verify that the language field is required when adding a new language."
)
@pytest.mark.order(12)
def test_language_required_field_validation(logged_in_page):

    logger.info("Checking required language field validation")

    language = LanguagesPage(logged_in_page)

    with allure.step("Navigate to Languages page"):
        language.navigate_to_languages_page()
        language.verify_languages_page()

    with allure.step("Submit empty language form"):
        language.click_add_button()
        language.click_save_button()

        language.verify_required_field_validation()

    logger.info("Required field validation successful")


@allure.title("Verify Cancel Button Functionality")
@allure.description(
    "Verify that the Cancel button closes the Add Language form."
)
@pytest.mark.order(13)
def test_language_cancel_button(logged_in_page):

    logger.info("Checking Cancel button functionality")

    language = LanguagesPage(logged_in_page)

    with allure.step("Navigate to Languages page"):
        language.navigate_to_languages_page()
        language.verify_languages_page()

    with allure.step("Click Add and Cancel"):
        language.click_add_button()
        language.click_cancel_button()

        language.verify_language_form_closed()

    logger.info("Cancel button working successfully")


@allure.title("Verify Duplicate Language Validation")
@allure.description(
    "Verify that an existing language cannot be added again."
)
@pytest.mark.order(14)
def test_duplicate_language_validation(logged_in_page):

    logger.info("Checking duplicate language validation")

    language = LanguagesPage(logged_in_page)

    with allure.step("Navigate to Languages page"):
        language.navigate_to_languages_page()
        language.verify_languages_page()

    with allure.step("Attempt to add duplicate language"):
        language.click_add_button()

        language.add_language(
            TestData.DUPLICATE_LANGUAGE_NAME
        )

        language.verify_duplicate_language_validation()

    logger.info("Duplicate language validation successful")


@allure.title("Verify Successful Language Creation")
@allure.description(
    "Verify that an admin user can successfully add Urdu language."
)
@pytest.mark.order(15)
def test_add_language_successfully(logged_in_page):

    logger.info("Adding Urdu language")

    language = LanguagesPage(logged_in_page)

    with allure.step("Navigate to Languages page"):
        language.navigate_to_languages_page()
        language.verify_languages_page()

    with allure.step("Add Urdu language"):
        language.click_add_button()

        language.add_language(
            TestData.LANGUAGE_NAME
        )

        language.verify_success_message(TestData.SUCCESS_MESSAGE)

    logger.info("Urdu language added successfully")


@allure.title("Verify Successful Language Deletion")
@allure.description(
    "Verify that an admin user can successfully delete Urdu language."
)
@pytest.mark.order(16)
def test_delete_language_successfully(logged_in_page):

    logger.info("Deleting Urdu language")

    language = LanguagesPage(logged_in_page)

    with allure.step("Navigate to Languages page"):
        language.navigate_to_languages_page()
        language.verify_languages_page()

    with allure.step("Delete Urdu language"):
        language.delete_language(
            TestData.LANGUAGE_NAME
        )

        language.verify_success_message(TestData.SUCCESS_DELETE_MESSAGE)

    logger.info("Urdu language deleted successfully")

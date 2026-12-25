
from playwright.sync_api import expect

from pages.basePage import BasePage


class LanguagesPage(BasePage):

    # Locators
    admin_menu = "//span[normalize-space()='Admin']"
    qualifications_menu = "//span[normalize-space()='Qualifications']"
    languages_option = "//a[normalize-space()='Languages']"
    languages_header = "//h6[normalize-space()='Languages']"

    add_button = "//button[normalize-space()='Add']"
    cancel_button = "//button[normalize-space()='Cancel']"
    language_input = "form.oxd-form input.oxd-input"
    save_button = "//button[normalize-space()='Save']"

    validation_message = "//span[contains(@class,'oxd-input-field-error-message')]"
    success_toast = ".oxd-toast--success"

    delete_selected_button = "//button[normalize-space()='Delete Selected']"
    confirm_delete_button = "//button[normalize-space()='Yes, Delete']"

    # Navigation
    def navigate_to_languages_page(self):
        self.click_element(self.admin_menu)
        self.click_element(self.qualifications_menu)
        self.click_element(self.languages_option)

    def verify_languages_page(self):
        self.verify_element_visible(self.languages_header)

    # Add Language
    def click_add_button(self):
        self.click_element(self.add_button)

    def click_save_button(self):
        self.click_element(self.save_button)

    def add_language(self, language_name):
        self.enter_text(self.language_input, language_name)
        self.click_save_button()

    # Validation
    def verify_required_field_validation(self):
        self.verify_element_visible(self.validation_message)

    def verify_duplicate_language_validation(self):
        self.verify_element_visible(self.validation_message)

    # Cancel Form
    def click_cancel_button(self):
        self.click_element(self.cancel_button)

    def verify_language_form_closed(self):
        expect(
            self.page.locator(self.language_input)
        ).not_to_be_visible()

    # Delete
    def delete_language(self, language_name):
        row = self.page.get_by_role("row").filter(
            has_text=language_name
        )

        row.locator("span.oxd-checkbox-input").click()

        self.click_element(self.delete_selected_button)
        self.click_element(self.confirm_delete_button)

    # Assertions
    def verify_success_message(self, message):
        self.verify_element_visible(self.success_toast)
        self.verify_element_contains_text(self.success_toast, message)

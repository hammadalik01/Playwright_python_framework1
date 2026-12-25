
from playwright.sync_api import expect

from pages.basePage import BasePage
from testData.test_data import TestData


class LicensesPage(BasePage):

    # ==================== Locators ====================

    admin_menu = "//span[normalize-space()='Admin']"
    qualifications_menu = "//span[normalize-space()='Qualifications']"
    licenses_option = "//a[normalize-space()='Licenses']"
    licenses_header = "//h6[normalize-space()='Licenses']"

    add_button = ".oxd-icon.bi-plus.oxd-button-icon"
    license_name_input = "form.oxd-form input.oxd-input"
    save_button = "//button[@type='submit']"
    success_toast = ".oxd-toast--success"

    confirm_delete_button = "//button[normalize-space()='Yes, Delete']"

    # ==================== Navigation ====================

    def navigate_to_admin(self):
        self.click_element(self.admin_menu)

    def navigate_to_licenses(self):
        self.click_element(self.qualifications_menu)
        self.click_element(self.licenses_option)

    def navigate_to_licenses_page(self):
        self.navigate_to_admin()
        self.navigate_to_licenses()

        self.verify_licenses_page()

    # ==================== Add License ====================

    def click_add_button(self):
        self.click_element(self.add_button)

    def enter_license_name(self, license_name):
        self.enter_text(self.license_name_input, license_name)

    def click_save_button(self):
        self.click_element(self.save_button)

    def add_license(self, license_name):
        self.enter_license_name(license_name)
        self.click_save_button()

    # ==================== Edit License ====================

    def edit_license(self, current_name, updated_name):

        row = self.page.get_by_role("row").filter(
            has_text=current_name
        )

        row.locator("button:has(i.bi-pencil-fill)").click()

        license_input = self.page.locator(self.license_name_input)

        expect(license_input).to_have_value(current_name)

        self.enter_license_name(updated_name)

        expect(license_input).to_have_value(updated_name)

        self.click_save_button()

        self.verify_success_message(TestData.SUCCESS_UPDATE_MESSAGE)

        self.verify_license_exists(updated_name)

    # ==================== Delete License ====================

    def delete_license(self, license_name):

        row = self.page.get_by_role("row").filter(
            has=self.page.get_by_text(license_name, exact=True)
        )

        row.locator("button:has(i.bi-trash)").click()

        self.click_element(self.confirm_delete_button)

    # ==================== Assertions ====================

    def verify_licenses_page(self):
        self.verify_element_visible(self.licenses_header)

    def verify_license_exists(self, license_name):

        row = self.page.get_by_role("row").filter(
            has=self.page.get_by_text(license_name, exact=True)
        )

        expect(row).to_be_visible()

    def verify_success_message(self, message):
        self.verify_element_visible(self.success_toast)
        self.verify_element_contains_text(self.success_toast, message)

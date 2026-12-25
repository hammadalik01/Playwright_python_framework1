
from playwright.sync_api import expect

from pages.basePage import BasePage
from testData.test_data import TestData


class ModulesPage(BasePage):

    # ==================== Locators ====================

    admin_menu = "//a[normalize-space()='Admin']"
    configuration_menu = "//span[normalize-space()='Configuration']"
    modules_option = "//a[normalize-space()='Modules']"
    modules_header = "//h6[normalize-space()='Module Configuration']"

    leave_module = (
        "//div[contains(@class,'orangehrm-module-field-row')]"
        "[.//p[normalize-space()='Leave Module']]"
        "//input[@type='checkbox']"
    )

    leave_module_toggle = (
        "//div[contains(@class,'orangehrm-module-field-row')]"
        "[.//p[normalize-space()='Leave Module']]"
        "//span[contains(@class,'oxd-switch-input')]"
    )

    save_button = "//button[@type='submit']"
    success_toast = ".oxd-toast--success"

    # ==================== Navigation ====================

    def navigate_to_modules_page(self):

        self.click_element(self.admin_menu)
        self.click_element(self.configuration_menu)
        self.click_element(self.modules_option)

        self.verify_element_visible(self.modules_header)

    # ==================== Disable Leave Module ====================

    def disable_leave_module(self):

        leave_checkbox = self.page.locator(self.leave_module)

        if leave_checkbox.is_checked():
            self.click_element(self.leave_module_toggle)

        expect(leave_checkbox).not_to_be_checked()

        self.click_element(self.save_button)

        self.verify_element_visible(self.success_toast)
        self.verify_element_contains_text(
            self.success_toast,
            TestData.SUCCESS_MESSAGE
        )

        expect(leave_checkbox).not_to_be_checked()

    # ==================== Enable Leave Module ====================

    def enable_leave_module(self):

        leave_checkbox = self.page.locator(self.leave_module)

        if not leave_checkbox.is_checked():
            self.click_element(self.leave_module_toggle)

        expect(leave_checkbox).to_be_checked()

        self.click_element(self.save_button)

        self.verify_element_visible(self.success_toast)
        self.verify_element_contains_text(
            self.success_toast,
            TestData.SUCCESS_MESSAGE
        )

        expect(leave_checkbox).to_be_checked()

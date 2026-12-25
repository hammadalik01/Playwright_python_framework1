
from playwright.sync_api import expect

from pages.basePage import BasePage


class MembershipPage(BasePage):

    # ==================== Locators ====================

    admin_menu = "//span[normalize-space()='Admin']"
    qualifications_menu = "//span[normalize-space()='Qualifications']"
    memberships_option = "//a[normalize-space()='Memberships']"
    memberships_header = "//h6[normalize-space()='Memberships']"

    add_button = "//button[normalize-space()='Add']"
    membership_input = "form.oxd-form input.oxd-input"
    save_button = "//button[@type='submit']"

    success_toast = ".oxd-toast--success"

    # Delete Locators
    delete_selected_button = "//button[normalize-space()='Delete Selected']"
    cancel_delete_button = "//button[normalize-space()='No, Cancel']"
    close_dialog_button = ".oxd-dialog-close-button"
    confirm_delete_button = "//button[normalize-space()='Yes, Delete']"

    # ==================== Navigation ====================

    def navigate_to_admin(self):
        self.click_element(self.admin_menu)

    def navigate_to_memberships(self):
        self.click_element(self.qualifications_menu)
        self.click_element(self.memberships_option)

    def navigate_to_memberships_page(self):
        self.navigate_to_admin()
        self.navigate_to_memberships()

    # ==================== Add Membership ====================

    def click_add_button(self):
        self.click_element(self.add_button)

    def enter_membership_name(self, membership_name):
        self.enter_text(self.membership_input, membership_name)

    def click_save_button(self):
        self.click_element(self.save_button)

    def add_membership(self, membership_name):
        self.enter_membership_name(membership_name)
        self.click_save_button()

    # ==================== Select Membership ====================

    def select_membership(self, membership_name):

        row = self.page.get_by_role("row").filter(
            has_text=membership_name
        )

        expect(row).to_be_visible()

        row.locator("span.oxd-checkbox-input").click()

    # ==================== Delete Actions ====================

    def click_delete_selected_button(self):
        self.click_element(self.delete_selected_button)

    def cancel_membership_deletion(self):
        self.click_element(self.cancel_delete_button)

    def close_delete_dialog(self):
        self.click_element(self.close_dialog_button)

    def confirm_membership_deletion(self):
        self.click_element(self.confirm_delete_button)

    def delete_membership(self, membership_name):
        self.select_membership(membership_name)
        self.click_delete_selected_button()
        self.confirm_membership_deletion()

    # ==================== Assertions ====================

    def verify_memberships_page(self):
        self.verify_element_visible(self.memberships_header)

    def verify_success_message(self, message):
        self.verify_element_visible(self.success_toast)
        self.verify_element_contains_text(self.success_toast, message)

    def verify_membership_exists(self, membership_name):

        row = self.page.get_by_role("row").filter(
            has_text=membership_name
        )

        expect(row).to_be_visible()

    def verify_membership_removed(self, membership_name):

        row = self.page.get_by_role("row").filter(
            has_text=membership_name
        )

        expect(row).to_have_count(0)

    def verify_delete_confirmation_visible(self):
        self.verify_element_visible(self.confirm_delete_button)

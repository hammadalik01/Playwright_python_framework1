from playwright.sync_api import expect

from pages.basePage import BasePage


class EducationPage(BasePage):

    # Locators
    admin_menu = "//span[normalize-space()='Admin']"
    qualifications_menu = "//span[normalize-space()='Qualifications']"
    education_option = "//a[normalize-space()='Education']"
    education_header = "//h6[normalize-space()='Education']"

    add_button = ".oxd-icon.bi-plus.oxd-button-icon"
    education_name_input = "form.oxd-form input.oxd-input"
    save_button = "//button[@type='submit']"
    success_toast = ".oxd-toast--success"

    #Edit Education Locators
    edit_input ="//input[@class='oxd-input oxd-input--focus']"
    edit_education_name_input = "form"
    edit_button = "//div[@role='table']//div[1]//div[1]//div[3]//div[1]//button[2]//i[1]"

    # Locators for Delete
    delete_button = "div:nth-child(4) > .oxd-table-row > div:nth-child(3) > .oxd-table-cell-actions > button"
    confirm_delete_button = "//button[normalize-space()='Yes, Delete']"



    # Actions
    def navigate_to_admin(self):
        self.click_element(self.admin_menu)

    def navigate_to_education(self):
        self.click_element(self.qualifications_menu)
        self.click_element(self.education_option)

    def navigate_to_education_page(self):
        self.navigate_to_admin()
        self.navigate_to_education()

    def click_add_button(self):
        self.click_element(self.add_button)

    def enter_education_name(self, education_name):
        self.enter_text(self.education_name_input, education_name)

    def click_save_button(self):
        self.click_element(self.save_button)

    def add_education(self, education_name):
        self.enter_education_name(education_name)
        self.click_save_button()

    # Assertions
    def verify_education_page(self):
        expect(
            self.page.locator(self.education_header)
        ).to_be_visible()

    # Getters
    def get_success_message(self):
        return self.page.locator(self.success_toast)

    #Actions For education Update
    def click_edit_button(self):
        self.click_element(self.edit_button)

    def edit_education_name(self, education_name):
        self.page.locator(self.edit_education_name_input).get_by_role("textbox").fill(education_name)

    def edit_education(self, education_name):
        self.click_edit_button()
        self.edit_education_name(education_name)
        self.click_save_button()


    # Actions For Delete

    def click_delete_button(self, education_name):
        row = self.page.get_by_role("row").filter(
            has_text=education_name
        )
        row.get_by_role("button").first.click()

    def confirm_delete_education(self):
        self.click_element(self.confirm_delete_button)

    def delete_education(self, education_name):
        self.click_delete_button(education_name)
        self.confirm_delete_education()




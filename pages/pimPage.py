from playwright.sync_api import expect

from pages.basePage import BasePage

class PimPage(BasePage):

    # Locators
    pim_menu = "//span[normalize-space()='PIM']"
    add_employee_tab = "//a[normalize-space()='Add Employee']"
    add_employee_header = "h6.orangehrm-main-title"
    first_name_input = "input[name='firstName']"
    middle_name_input = "input[name='middleName']"
    last_name_input = "input[name='lastName']"
    save_button = "button[type='submit']"
    personal_details_header = "//h6[normalize-space()='Personal Details']"


    # Actions
    def navigate_to_pim(self):
        # Wait until PIM menu is visible
        self.wait_for_element_visible(self.pim_menu)
        # Click PIM menu
        self.click_element(self.pim_menu)

    def click_on_add_employee(self):
        self.click_element(self.add_employee_tab)

    # Click Save
    def click_save_button(self):
        self.click_element(self.save_button)

    # Complete Add Employee Form
    def add_employee(self, first_name, middle_name, last_name):
        self.enter_text(self.first_name_input, first_name)
        self.enter_text(self.middle_name_input, middle_name)
        self.enter_text(self.last_name_input, last_name)
        self.click_save_button()

        # Assertions

    def verify_personal_details_page(self):
        expect(
            self.page.locator(self.personal_details_header)
        ).to_be_visible()




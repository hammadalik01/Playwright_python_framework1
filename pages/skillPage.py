
from pages.basePage import BasePage


class SkillPage(BasePage):

    # Locators
    admin_menu = "//span[normalize-space()='Admin']"
    qualifications_menu = "//span[normalize-space()='Qualifications']"
    skills_option = "//a[normalize-space()='Skills']"
    skills_header = "//h6[normalize-space()='Skills']"
    add_button = ".oxd-icon.bi-plus.oxd-button-icon"
    skill_name_input = "form.oxd-form input.oxd-input"
    description_input = "textarea[placeholder='Type description here']"
    save_button = "//button[@type='submit']"
    success_toast = ".oxd-toast--success"

    # Actions
    def navigate_to_admin(self):
        self.click_element(self.admin_menu)

    def navigate_to_skills(self):
        self.click_element(self.qualifications_menu)
        self.click_element(self.skills_option)

    def navigate_to_skills_page(self):
        self.navigate_to_admin()
        self.navigate_to_skills()

    def click_add_button(self):
        self.click_element(self.add_button)

    def enter_skill_name(self, skill_name):
        self.enter_text(self.skill_name_input, skill_name)

    def enter_description(self, description):
        self.enter_text(self.description_input, description)

    def click_save_button(self):
        self.click_element(self.save_button)

    def add_skill(self, skill_name, description):
        self.enter_skill_name(skill_name)
        self.enter_description(description)
        self.click_save_button()

    # Assertions
    def verify_skills_page(self):
        self.verify_element_visible(self.skills_header)

    def verify_success_message(self, message):
        self.verify_element_visible(self.success_toast)
        self.verify_element_contains_text(self.success_toast, message)

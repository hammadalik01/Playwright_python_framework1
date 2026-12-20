import re
from pages.basePage import BasePage
from playwright.sync_api import expect


class AdminPage(BasePage):

    # Locators
    admin_menu = "//span[normalize-space()='Admin']"
    job_title_input = "(//input)[2]"
    description_input = "textarea[placeholder='Type description here']"
    add_button = "//button[normalize-space()='Add']"
    note_input = "textarea[placeholder='Add note']"
    save_button = "button[type='submit']"


    # Actions

    def navigate_to_admin(self):
        self.click_element(self.admin_menu)

    def click_job_dropdown(self):
        self.page.get_by_role("listitem").filter(has_text="Job").click()

    def click_job_titles_option(self):
        self.page.get_by_text("Job Titles", exact=True).click()

    def navigate_to_job_titles(self):
        self.click_job_dropdown()
        self.click_job_titles_option()

    def click_add_button(self):
        self.click_element(self.add_button)

    def enter_job_title(self, job_title):
        self.enter_text(self.job_title_input, job_title)

    def enter_description(self, description):
        self.enter_text(self.description_input, description)

    def enter_note(self, note):
        self.enter_text(self.note_input, note)

    def click_save_button(self):
        self.click_element(self.save_button)

    def add_job_title(self, job_title, description, note):
        self.enter_job_title(job_title)
        self.enter_description(description)
        self.enter_note(note)
        self.click_save_button()

    # Assertions
    def verify_job_titles_page(self):
        expect(self.page).to_have_url(
            re.compile(r".*/web/index\.php/admin/viewJobTitleList$")
    )

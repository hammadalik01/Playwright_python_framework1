from pages.basePage import BasePage


class LoginPage(BasePage):
    # Locators
    username_input = "input[name='username']"
    password_input = "input[name='password']"
    login_button = "button[type='submit']"

    # Login method
    def login(self, username, password):

        self.wait_for_element_visible(self.username_input)
        self.enter_text(self.username_input, username)
        self.enter_text(self.password_input, password)
        self.click_element(self.login_button)

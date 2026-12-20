
from pages.basePage import BasePage
from utilities.logger import logger


class LoginPage(BasePage):

    # Locators
    username_input = "input[name='username']"
    password_input = "input[name='password']"
    login_button = "button[type='submit']"

    # Login method
    def login(self, username, password):


        self.wait_for_element_visible(self.username_input)

        logger.info("Username field is visible")

        self.enter_text(self.username_input, username)
        logger.info("Username entered successfully")

        self.enter_text(self.password_input, password)
        logger.info("Password entered successfully")

        self.click_element(self.login_button)
        logger.info("Login button clicked")

        logger.info("Login process completed")

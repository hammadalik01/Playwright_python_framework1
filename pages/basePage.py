from playwright.sync_api import expect
from utilities.logger import logger

class BasePage:

    def __init__(self, page):
        self.page = page

    # ==================== Common Actions ====================

    def click_element(self, locator):

        logger.info(f"Clicking element: {locator}")

        self.page.locator(locator).click()

        logger.info(f"Successfully clicked: {locator}")

    def enter_text(self, locator, text):

        logger.info(f"Entering text into: {locator}")

        self.page.locator(locator).fill(text)

        logger.info(f"Successfully entered text into: {locator}")

    def get_text(self, locator):

        logger.info(f"Getting text from: {locator}")

        return self.page.locator(locator).text_content()

    def wait_for_element_visible(self, locator):

        logger.info(f"Waiting for element: {locator}")

        self.page.locator(locator).wait_for(state="visible")

        logger.info(f"Element is visible: {locator}")

    # ==================== Common Assertions ====================

    def verify_element_visible(self, locator):

        expect(
            self.page.locator(locator)
        ).to_be_visible()

    def verify_element_contains_text(self, locator, text):

        expect(
            self.page.locator(locator)
        ).to_contain_text(text)

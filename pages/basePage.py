from utilities.logger import logger

class BasePage:

    def __init__(self, page):
        self.page = page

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

from pages.basePage import BasePage

class DashboardPage(BasePage):

    # Locators
    pim_menu = "//span[normalize-space()='PIM']"

    def navigate_to_pim(self):

        # Wait until PIM menu is visible
        self.wait_for_element_visible(self.pim_menu)
        # Click PIM menu
        self.click_element(self.pim_menu)
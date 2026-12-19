import re
from playwright.sync_api import expect
from pages.dashboardPage import DashboardPage

def test_navigate_to_pim(logged_in_page):

    dashboard = DashboardPage(logged_in_page)
    dashboard.navigate_to_pim()
    logged_in_page.wait_for_url(
        "**/web/index.php/pim/viewEmployeeList"
    )


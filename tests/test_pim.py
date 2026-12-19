import re
from playwright.sync_api import expect
from pages.pimPage import PimPage
from testData.test_data import TestData

def test_add_employee_successfully(logged_in_page):

    pim = PimPage(logged_in_page)
    pim.navigate_to_pim()
    pim.click_on_add_employee()
    pim.add_employee(
        TestData.FIRST_NAME,
        TestData.Middle_NAME,
        TestData.LAST_NAME
    )
    pim.verify_personal_details_page()

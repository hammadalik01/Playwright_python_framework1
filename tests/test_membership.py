
import pytest
import allure

from pages.membershipPage import MembershipPage
from testData.test_data import TestData
from utilities.logger import logger


@pytest.mark.order(17)
@allure.title("Verify Successful Membership Creation")
@allure.description(
    "Verify that an admin user can successfully add a new membership."
)
def test_add_membership_successfully(logged_in_page):

    logger.info("Creating new membership")

    membership = MembershipPage(logged_in_page)

    with allure.step("Navigate to Memberships page"):
        membership.navigate_to_memberships_page()
        membership.verify_memberships_page()

    with allure.step("Add HCI membership"):
        membership.click_add_button()
        membership.add_membership(TestData.MEMBERSHIP_NAME)

        membership.verify_success_message(
            TestData.SUCCESS_MESSAGE
        )

        membership.verify_membership_exists(
            TestData.MEMBERSHIP_NAME
        )

    logger.info("HCI membership added successfully")


@pytest.mark.order(18)
@allure.title("Verify Membership Deletion Cancellation")
@allure.description(
    "Verify that clicking No, Cancel keeps the membership record."
)
def test_cancel_membership_deletion(logged_in_page):

    logger.info("Checking membership deletion cancellation")

    membership = MembershipPage(logged_in_page)

    with allure.step("Navigate to Memberships page"):
        membership.navigate_to_memberships_page()
        membership.verify_memberships_page()

    with allure.step("Select HCI and cancel deletion"):
        membership.select_membership(TestData.MEMBERSHIP_NAME)
        membership.click_delete_selected_button()
        membership.cancel_membership_deletion()

        membership.verify_membership_exists(
            TestData.MEMBERSHIP_NAME
        )

    logger.info("Membership deletion cancellation successful")


@pytest.mark.order(19)
@allure.title("Verify Delete Confirmation Dialog Close")
@allure.description(
    "Verify that closing the delete confirmation dialog keeps the membership."
)
def test_close_membership_delete_dialog(logged_in_page):

    logger.info("Checking delete confirmation dialog close")

    membership = MembershipPage(logged_in_page)

    with allure.step("Navigate to Memberships page"):
        membership.navigate_to_memberships_page()
        membership.verify_memberships_page()

    with allure.step("Close delete confirmation dialog"):
        membership.select_membership(TestData.MEMBERSHIP_NAME)
        membership.click_delete_selected_button()

        membership.verify_delete_confirmation_visible()
        membership.close_delete_dialog()

        membership.verify_membership_exists(
            TestData.MEMBERSHIP_NAME
        )

    logger.info("Delete confirmation dialog closed successfully")


@pytest.mark.order(20)
@allure.title("Verify Successful Membership Deletion")
@allure.description(
    "Verify that an admin user can successfully delete HCI membership."
)
def test_delete_membership_successfully(logged_in_page):

    logger.info("Deleting HCI membership")

    membership = MembershipPage(logged_in_page)

    with allure.step("Navigate to Memberships page"):
        membership.navigate_to_memberships_page()
        membership.verify_memberships_page()

    with allure.step("Confirm HCI membership deletion"):
        membership.select_membership(TestData.MEMBERSHIP_NAME)
        membership.click_delete_selected_button()
        membership.confirm_membership_deletion()

        membership.verify_success_message(
            TestData.SUCCESS_DELETE_MESSAGE
        )

        membership.verify_membership_removed(
            TestData.MEMBERSHIP_NAME
        )

    logger.info("HCI membership deleted successfully")

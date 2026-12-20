import pytest
import allure
from pages.adminPage import AdminPage
from utilities.csv_reader import get_job_title_data
from utilities.logger import logger


@allure.title("Verify Successful Job Title Creation - {job_title}")
@allure.description("Verify admin can successfully create a new job title.")
@pytest.mark.order(4)
@pytest.mark.parametrize(
    "job_title, description, note",
    get_job_title_data()
)
def test_add_job_title_successfully(
        logged_in_page,
        job_title,
        description,
        note
):

    logger.info("========== Admin Test Started ==========")
    logger.info(f"Job Title being created: {job_title}")

    admin = AdminPage(logged_in_page)

    with allure.step("Navigate to Admin"):
        logger.info("Navigating to Admin")

        admin.navigate_to_admin()

        logger.info("Successfully navigated to Admin")

    with allure.step("Navigate to Job Titles"):
        logger.info("Navigating to Job Titles")

        admin.navigate_to_job_titles()
        admin.verify_job_titles_page()

        logger.info("Job Titles page verified successfully")

    with allure.step("Add new Job Title"):
        logger.info(f"Adding new Job Title: {job_title}")

        admin.click_add_button()

        admin.add_job_title(
            job_title,
            description,
            note
        )

        logger.info(f"Job Title submitted: {job_title}")

    with allure.step("Verify Job Title creation"):
        logger.info(f"Verifying Job Title: {job_title}")

        admin.verify_job_titles_page()

        logger.info(f"Job Title created successfully: {job_title}")

    logger.info("========== Admin Test Passed ==========")

import pytest
import allure

from pages.nationalityPage import NationalityPage
from utilities.logger import logger


@allure.title("Verify Total Nationality Record Count")
@allure.description(
    "Verify that the total nationality records match the records displayed across all pages."
)
@pytest.mark.order(22)
def test_verify_nationality_record_count(logged_in_page):

    logger.info("Starting nationality record count test")

    nationality_page = NationalityPage(logged_in_page)

    with allure.step("Navigate to Nationalities page"):
        nationality_page.navigate_to_nationalities_page()

    with allure.step("Get total record count"):
        total_records = nationality_page.get_total_records()

    with allure.step("Count records across all pages"):
        counted_records = nationality_page.count_records_across_pages()

    with allure.step("Verify total records"):
        assert counted_records == total_records, (
            f"Expected {total_records} records, "
            f"but counted {counted_records} records."
        )

    logger.info("Nationality record count test passed")

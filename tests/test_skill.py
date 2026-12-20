
import pytest
import allure
from playwright.sync_api import expect

from pages.skillPage import SkillPage
from testData.test_data import TestData
from utilities.logger import logger


@allure.title("Verify Successful Skill Creation")
@allure.description(
    "Verify that an admin user can successfully create a new skill."
)
@pytest.mark.order(5)
def test_add_skill_successfully(logged_in_page):

    logger.info("Creating new skill")

    skill = SkillPage(logged_in_page)

    with allure.step("Navigate to Skills page"):
        skill.navigate_to_skills_page()
        skill.verify_skills_page()

    with allure.step("Create and verify Skill"):
        skill.click_add_button()

        skill.add_skill(
            TestData.SKILL_NAME,
            TestData.SKILL_DESCRIPTION
        )

        expect(skill.get_success_message()).to_be_visible()
        expect(skill.get_success_message()).to_contain_text(TestData.SUCCESS_MESSAGE)

    logger.info("Skill created successfully")


import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:

    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # Open OrangeHRM
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    # Login
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()

    # Navigate to Admin
    page.get_by_role("link", name="Admin").click()

    # Navigate to Job Titles
    page.get_by_role("listitem").filter(has_text="Job").click()
    page.get_by_role("menuitem", name="Job Titles").click()

    # Click Add
    page.get_by_role("button", name=" Add").click()

    # Enter Job Title
    page.get_by_role("textbox").nth(1).fill("SQA")

    # Enter Description
    page.get_by_role("textbox", name="Type description here").fill("Web testing")

    # Enter Note
    page.get_by_role("textbox", name="Add note").fill("Here is free")

    # Save
    page.get_by_role("button", name="Save").click()

    # Assertion: Verify Job Title is created
    expect(page.get_by_text("SQA", exact=True)).to_be_visible()

    print("Job Title SQA added successfully!")

    # Close browser
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)

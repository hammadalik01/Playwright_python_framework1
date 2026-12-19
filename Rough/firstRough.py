
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:

    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # Open OrangeHRM
    page.goto(
        "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    )

    # Login
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()

    # Verify dashboard
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()

    # Navigate to PIM
    page.get_by_role("link", name="PIM").click()
    page.get_by_role("link", name="Add Employee").click()

    # Add Employee Details
    page.get_by_role("textbox", name="First Name").fill("hammad")
    page.get_by_role("textbox", name="Middle Name").fill("Ali")
    page.get_by_role("textbox", name="Last Name").fill("khan")

    # Save Employee
    page.get_by_role("button", name="Save").click()

    # Verify employee was added
    expect(page.get_by_role("heading", name="Personal Details")).to_be_visible()

    # Close browser
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)

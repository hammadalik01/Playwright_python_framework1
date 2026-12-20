import os
import pytest
import allure

from playwright.sync_api import sync_playwright
from pages.loginPage import LoginPage
from utilities.config_reader import ConfigReader


# --------------------------------------------------
# Authentication State Path
# --------------------------------------------------

def get_auth_state_path(worker_id):

    auth_file_name = f"user_state_{worker_id}.json"

    return os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".auth",
            auth_file_name
        )
    )


# --------------------------------------------------
# Playwright and Browser Fixtures
# --------------------------------------------------

@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance):

    browser = playwright_instance.chromium.launch(
        headless=False,
        slow_mo=500
    )

    try:
        yield browser

    finally:
        browser.close()


# --------------------------------------------------
# Authentication Fixture
# --------------------------------------------------

@pytest.fixture(scope="session")
def create_auth_state(browser, request):

    # Identify the current parallel worker
    worker_id = getattr(
        request.config,
        "workerinput",
        {}
    ).get("workerid", "master")

    # Each worker gets its own authentication file
    auth_state_path = get_auth_state_path(worker_id)

    os.makedirs(
        os.path.dirname(auth_state_path),
        exist_ok=True
    )

    if os.path.exists(auth_state_path):
        os.remove(auth_state_path)

    context = browser.new_context()

    try:
        page = context.new_page()

        page.goto(ConfigReader.QA_URL)

        login = LoginPage(page)

        login.login(
            ConfigReader.USERNAME,
            ConfigReader.PASSWORD
        )

        page.wait_for_url("**/dashboard/**")

        context.storage_state(
            path=auth_state_path
        )

        print(f"\nLogin executed successfully by {worker_id}")

    finally:
        context.close()

    yield auth_state_path

    if os.path.exists(auth_state_path):
        os.remove(auth_state_path)

        print(f"\nAuthentication state cleaned up by {worker_id}")


# --------------------------------------------------
# Authenticated Page Fixture
# --------------------------------------------------

@pytest.fixture(scope="function")
def logged_in_page(browser, create_auth_state):

    context = browser.new_context(
        storage_state=create_auth_state
    )

    page = context.new_page()

    try:
        page.goto(ConfigReader.QA_URL)

        page.wait_for_url("**/dashboard/**")

        yield page

    finally:
        context.close()


# --------------------------------------------------
# Unauthenticated Page Fixture
# --------------------------------------------------

@pytest.fixture(scope="function")
def unauthenticated_page(browser):

    context = browser.new_context()
    page = context.new_page()

    try:
        yield page

    finally:
        context.close()


# Alias for tests that currently use the name "page"
@pytest.fixture(scope="function")
def page(unauthenticated_page):
    return unauthenticated_page


# --------------------------------------------------
# Allure Screenshot for Failed Tests
# --------------------------------------------------

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    # Capture screenshot for failed test execution
    if report.when == "call" and report.failed:

        page = (
            item.funcargs.get("logged_in_page")
            or item.funcargs.get("page")
            or item.funcargs.get("unauthenticated_page")
        )

        if page:

            try:
                screenshot = page.screenshot(
                    full_page=True
                )

                allure.attach(
                    screenshot,
                    name=f"{item.name}-Failed-Screenshot",
                    attachment_type=allure.attachment_type.PNG
                )

                print(
                    f"\nScreenshot attached for failed test: {item.name}"
                )

            except Exception as error:

                print(
                    f"\nScreenshot capture failed: {error}"
                )

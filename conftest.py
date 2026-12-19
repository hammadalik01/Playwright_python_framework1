import pytest
from playwright.sync_api import sync_playwright

from pages.loginPage import LoginPage
from utilities.config_reader import ConfigReader


# Start Playwright once
@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


# Launch each browser once per test session
#@pytest.fixture(scope="session", params=["chromium", "firefox", "webkit"])
@pytest.fixture(scope="session", params=["chromium"])
def browser(request, playwright_instance):
    browser_type = getattr(playwright_instance, request.param)
    browser = browser_type.launch(headless=False)
    yield browser
    browser.close()


# Create a new browser context for every test
@pytest.fixture(scope="function")
def context(browser):
    context = browser.new_context()
    yield context
    context.close()


# Create a new page for every test
@pytest.fixture(scope="function")
def page(context):
    page = context.new_page()
    yield page
    page.close()

# Login automatically before every test that requests this fixture
@pytest.fixture(scope="function")
def logged_in_page(page):
    page.goto(ConfigReader.QA_URL)

    login = LoginPage(page)
    login.login(ConfigReader.USERNAME, ConfigReader.PASSWORD)

    return page

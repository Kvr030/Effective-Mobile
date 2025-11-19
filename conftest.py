import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "headless": False
    }


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)
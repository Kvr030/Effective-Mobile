import pytest
from playwright.sync_api import sync_playwright

from pages.main_page import MainPage


@pytest.fixture(scope="session")
def browser():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    yield browser
    browser.close()
    playwright.stop()

@pytest.fixture(scope="session")
def context(browser):
    context = browser.new_context()
    yield context
    context.close()

@pytest.fixture(scope="session")  # Меняем на session!
def page(context):
    """Одна страница на все тесты"""
    page = context.new_page()
    page.set_default_timeout(30000)
    yield page
    # Не закрываем страницу до конца всех тестов

@pytest.fixture(scope="session")  # Меняем на session!
def main_page(page):
    """MainPage создается один раз с открытой страницей"""
    main_page = MainPage(page)
    main_page.open()
    return main_page
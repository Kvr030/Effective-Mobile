import pytest
import allure
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Настройки контекста браузера"""
    return {
        **browser_context_args,
        "viewport": {"width": 1920, "height": 1080},
        "ignore_https_errors": True,
    }


@pytest.fixture(scope="session")
def browser(playwright, pytestconfig):
    """Создает браузер с учетом опции --headed"""
    # Получаем значение флага --headed из командной строки
    headed = pytestconfig.getoption("--headed")

    browser = playwright.chromium.launch(
        headless=not headed,  # Если --headed, то headless=False
        args=["--disable-dev-shm-usage", "--no-sandbox"]
    )

    yield browser
    browser.close()


@pytest.fixture(scope="session")
def context(browser, browser_context_args):
    """Создает контекст браузера"""
    context = browser.new_context(**browser_context_args)

    # Скрываем автоматизацию
    context.add_init_script("""
        Object.defineProperty(navigator, 'webdriver', {
            get: () => undefined,
        });
    """)

    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context):
    """Создает новую страницу для каждого теста"""
    page = context.new_page()
    page.set_default_timeout(30000)
    yield page
    page.close()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Добавляет скриншоты при падении тестов"""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        try:
            page = item.funcargs["page"]
            screenshot = page.screenshot()
            allure.attach(
                screenshot,
                name="failure_screenshot",
                attachment_type=allure.attachment_type.PNG
            )
        except Exception as e:
            print(f"Не удалось сделать скриншот: {e}")
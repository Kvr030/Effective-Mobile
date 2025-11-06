from playwright.sync_api import Page, expect
import allure


class MainPage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://effective-mobile.ru"

        # Локаторы для навигационного меню
        self.navigation_menu = "nav"

    @allure.step("Открыть главную страницу")
    def open(self):
        self.page.goto(self.base_url)
        self.wait_for_page_loaded()
        return self

    @allure.step("Дождаться загрузки страницы")
    def wait_for_page_loaded(self):
        """Умное ожидание загрузки страницы"""
        expect(self.page.locator("body")).to_be_attached()

    @allure.step("Найти и кликнуть на ссылку '{link_text}'")
    def click_navigation_link(self, link_text: str):
        """Кликает на ссылку в навигации с умным ожиданием"""
        # Ищем ссылку по тексту
        link_locator = self.page.get_by_role("link", name=link_text).first

        with allure.step(f"Проверяем что ссылка '{link_text}' доступна"):
            expect(link_locator).to_be_visible()
            expect(link_locator).to_be_enabled()

        with allure.step(f"Кликаем на ссылку '{link_text}'"):
            link_locator.click()

        # Ждем навигации
        self.page.wait_for_url("**/*")

        return self.page.url

    @allure.step("Проверить что URL содержит текст '{expected_text}'")
    def url_should_contain(self, expected_text: str):
        """Проверяет что текущий URL содержит ожидаемый текст"""
        expect(self.page).to_have_url(f"**/*{expected_text}*")

    @allure.step("Сделать скриншот")
    def take_screenshot(self, name="screenshot"):
        allure.attach(
            self.page.screenshot(),
            name=name,
            attachment_type=allure.attachment_type.PNG
        )
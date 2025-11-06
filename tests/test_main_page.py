import pytest
import allure
from playwright.sync_api import expect


@allure.epic("Главная страница Effective Mobile")
@allure.feature("Навигация по сайту")
class TestMainPageNavigation:

    @allure.title("Тест перехода на главную страницу через лого")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_main_page_navigation(self, page):  # Используем фикстуру page
        """
        Тест проверяет переход на главную страницу через клик по логотипу
        """
        with allure.step("Открываем главную страницу"):
            page.goto("https://effective-mobile.ru/")

        with allure.step("Кликаем на логотип сайта"):
            logo = page.locator('[data-elem-id="1680606406475"]')
            expect(logo).to_be_visible()
            logo.click()

        with allure.step("Проверяем что URL содержит #main"):
            expect(page).to_have_url("https://effective-mobile.ru/#main")

        with allure.step("Проверяем что страница загружена"):
            expect(page.locator("body")).to_be_attached()

        with allure.step("Делаем скриншот для отчета"):
            allure.attach(
                page.screenshot(),
                name="main_page_after_logo_click",
                attachment_type=allure.attachment_type.PNG
            )
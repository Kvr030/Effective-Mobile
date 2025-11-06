from playwright.sync_api import Page, expect
import allure


class MainPage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://effective-mobile.ru"

        # Локаторы навигации
        self.logo = page.locator('//*[@data-elem-id="1680606406475"]')
        self.about_us_nav = page.locator('//*[@data-elem-id="1680606406481"]')
        self.services_nav = page.locator('//*[@data-elem-id="1680606406485"]')
        self.projects_nav = page.locator('//*[@data-elem-id="1680606406489"]')
        self.reviews_nav = page.locator('//*[@data-elem-id="1706704571141"]')
        self.contacts_nav = page.locator('//*[@data-elem-id="1680606406492"]')

        # Локаторы контента
        self.about_us_title = page.locator('//*[@data-elem-id="1680508197707"]')
        self.services_title = page.locator('//*[@data-elem-id="1680510339488"]')
        self.contacts_block = page.locator('//*[@data-elem-id="1680516225306"]')
        self.projects_slider = page.locator('//*[@id="carousel_572838727"]')
        self.reviews_slider = page.locator('//*[@id="carousel_699930013"]')

    @allure.step("Открыть главную страницу")
    def open(self):
        self.page.goto(self.base_url)
        return self

    @allure.step("Вернуться на главную страницу")
    def return_to_main(self):
        self.page.goto(self.base_url)
        return self

    @allure.step("Кликнуть на навигационный элемент")
    def click_navigation_element(self, element):
        expect(element).to_be_visible()
        element.click()
        return self

    @allure.step("Проверить контент элемента")
    def verify_content_element(self, element, expected_text: str = None, element_name: str = ""):
        expect(element).to_be_visible()
        if expected_text:
            expect(element).to_have_text(expected_text)
        return self

    @allure.step("Проверить URL заканчивается на '{suffix}'")
    def url_should_end_with(self, suffix: str):
        expect(self.page).to_have_url(self.base_url + suffix)
        return self

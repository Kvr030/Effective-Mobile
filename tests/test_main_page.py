import pytest
import allure
from pages.main_page import MainPage

@pytest.mark.regression
@allure.epic("Главная страница Effective Mobile")
@allure.feature("Навигация по сайту")
class TestMainPageNavigation:

    @allure.title("Тест навигации через логотип")
    def test_logo_navigation(self, main_page):
        main_page.click_navigation_element(main_page.logo)
        main_page.url_should_end_with("/#main")

    @allure.title("Тест перехода в раздел 'О нас'")
    def test_about_us_navigation(self, main_page):
        main_page.return_to_main()
        main_page.click_navigation_element(main_page.about_us_nav)
        main_page.url_should_end_with("/#about")
        main_page.verify_content_element(main_page.about_us_title, "О нас")

    @allure.title("Тест перехода в раздел 'Услуги'")
    def test_services_navigation(self, main_page):
        main_page.return_to_main()
        main_page.click_navigation_element(main_page.services_nav)
        main_page.url_should_end_with("/#moreinfo")
        main_page.verify_content_element(main_page.services_title, "услуги")

    @allure.title("Тест перехода в раздел 'Проекты'")
    def test_projects_navigation(self, main_page):
        main_page.return_to_main()
        main_page.click_navigation_element(main_page.projects_nav)
        main_page.url_should_end_with("/#cases")
        main_page.verify_content_element(main_page.projects_slider, None)

    @allure.title("Тест перехода в раздел 'Отзывы'")
    def test_reviews_navigation(self, main_page):
        main_page.return_to_main()
        main_page.click_navigation_element(main_page.reviews_nav)
        main_page.url_should_end_with("/#Reviews")
        main_page.verify_content_element(main_page.reviews_slider, None)

    @allure.title("Тест перехода в раздел 'Контакты'")
    def test_contacts_navigation(self, main_page):
        main_page.return_to_main()
        main_page.click_navigation_element(main_page.contacts_nav)
        main_page.url_should_end_with("/#contacts")
        main_page.verify_content_element(main_page.contacts_block, "контакты")

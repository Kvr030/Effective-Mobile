from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.get_by_placeholder("username")
        self.password_input = page.get_by_placeholder("password")
        self.login_button = page.get_by_role('button', name='Login')
        self.error_message = page.locator("[data-test='error']")

    def navigate(self):
        self.page.goto("https://www.saucedemo.com")

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def should_have_error_message(self, expected_message: str = None):
        expect(self.error_message).to_be_visible()
        if expected_message:
            expect(self.error_message).to_contain_text(expected_message)

    def should_be_successfully_logged_in(self):
        expect(self.page).to_have_url("https://www.saucedemo.com/inventory.html")
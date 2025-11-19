import allure


@allure.feature("Login Tests")
class TestLogin:

    @allure.title("Successful login with standard user")
    def test_successful_login_standard_user(self, login_page):
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
        login_page.should_be_successfully_logged_in()

    @allure.title("Successful login with problem user")
    def test_successful_login_problem_user(self, login_page):
        login_page.navigate()
        login_page.login("problem_user", "secret_sauce")
        login_page.should_be_successfully_logged_in()

    @allure.title("Failed login with locked out user")
    def test_locked_out_user(self, login_page):
        login_page.navigate()
        login_page.login("locked_out_user", "secret_sauce")
        login_page.should_have_error_message("Sorry, this user has been locked out")

    @allure.title("Failed login with invalid credentials")
    def test_invalid_credentials(self, login_page):
        login_page.navigate()
        login_page.login("invalid_user", "wrong_password")
        login_page.should_have_error_message("do not match any user")

    @allure.title("Failed login with username but no password")
    def test_login_without_password(self, login_page):
        login_page.navigate()
        login_page.login("standard_user", "")
        login_page.should_have_error_message("Password is required")
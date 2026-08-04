import pytest

from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


class TestLogout:

    def test_login(self, driver):
        login = LoginPage(driver)

        login.open()

        login.login("standard_user", "secret_sauce")

        assert "inventory" in driver.current_url
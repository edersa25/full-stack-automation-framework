import pytest

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


class TestLogin:

    def test_valid_login(self, driver):
        login = LoginPage(driver)

        login.open()

        login.login("standard_user", "secret_sauce")

        dashboard = DashboardPage(driver)

        assert dashboard.is_loaded()
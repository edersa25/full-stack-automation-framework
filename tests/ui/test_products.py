import pytest

from pages.login_page import LoginPage
from pages.products_page import ProductsPage

pytestmark = pytest.mark.ui


class TestProducts:

    def test_inventory_exists(self, driver):

        login = LoginPage(driver)

        login.open()

        login.login("standard_user", "secret_sauce")

        products = ProductsPage(driver)

        assert products.inventory_count() > 0

    def test_add_to_cart(self, driver):

        login = LoginPage(driver)

        login.open()

        login.login("standard_user", "secret_sauce")

        products = ProductsPage(driver)

        products.add_backpack_to_cart()

        assert products.cart_count() == "1"
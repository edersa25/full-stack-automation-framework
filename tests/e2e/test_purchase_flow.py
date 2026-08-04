import pytest

from pages.login_page import LoginPage
from pages.products_page import ProductsPage


@pytest.mark.e2e
class TestPurchaseFlow:

    def test_purchase_flow(self, driver):

        login = LoginPage(driver)

        login.open()

        login.login("standard_user", "secret_sauce")

        products = ProductsPage(driver)

        assert products.inventory_count() == 6

        products.add_backpack_to_cart()

        assert products.cart_count() == "1"

        products.open_cart()

        assert products.cart_item_name() == "Sauce Labs Backpack"
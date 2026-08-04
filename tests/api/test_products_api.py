from api.products_api import ProductsAPI
import pytest


@pytest.mark.api
class TestProductsAPI:
    def test_get_products(self):
        response = ProductsAPI().get_products()

        assert response.status_code == 200
        assert isinstance(response.json(), list)
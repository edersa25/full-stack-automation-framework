from api.products_api import ProductsAPI
import pytest


@pytest.mark.api
class TestProductsAPI:

    def test_get_products(self):
        response = ProductsAPI().get_products()

        print(f"URL: {response.url}")
        print(f"Status: {response.status_code}")
        print(f"Body: {response.text}")

        assert response.status_code == 200

        products = response.json()

        assert isinstance(products, list)
        assert len(products) > 0
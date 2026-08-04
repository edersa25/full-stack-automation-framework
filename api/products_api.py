from api.api_client import APIClient
from config.settings import settings


class ProductsAPI:
    def __init__(self):
        self.client = APIClient(settings.api_base_url)

    def get_products(self):
        return self.client.get("/products")

    def get_product(self, product_id):
        return self.client.get(f"/products/{product_id}")
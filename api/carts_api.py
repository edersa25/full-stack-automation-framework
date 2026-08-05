from api.api_client import APIClient
from config.settings import settings


class OrdersAPI:
    def __init__(self):
        self.client = APIClient(settings.api_base_url)

    def create_order(self, data):
        return self.client.post("/orders", data)

    def get_order(self, order_id):
        return self.client.get(f"/orders/{order_id}")
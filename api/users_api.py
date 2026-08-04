from api.api_client import APIClient
from config.settings import settings


class UsersAPI:
    def __init__(self):
        self.client = APIClient(settings.api_base_url)

    def get_users(self):
        return self.client.get("/users")

    def get_user(self, user_id):
        return self.client.get(f"/users/{user_id}")
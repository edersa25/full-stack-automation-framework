from api.users_api import UsersAPI
import pytest


@pytest.mark.api
class TestUsersAPI:

    def test_get_users(self):
        response = UsersAPI().get_users()

        print(f"URL: {response.url}")
        print(f"Status: {response.status_code}")
        print(f"Body: {response.text}")

        assert response.status_code == 200

        users = response.json()

        assert isinstance(users, list)
        assert len(users) > 0
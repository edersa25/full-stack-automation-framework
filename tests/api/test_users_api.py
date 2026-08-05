from api.users_api import UsersAPI
import pytest


from api.users_api import UsersAPI
import pytest


@pytest.mark.api
class TestUsersAPI:

    def test_get_users(self):
        response = UsersAPI().get_users()

        assert response.status_code == 200

        data = response.json()

        assert "users" in data
        assert isinstance(data["users"], list)
        assert len(data["users"]) > 0
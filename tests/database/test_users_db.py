from database.repository import UserRepository
import pytest


@pytest.mark.database
class TestUsersDatabase:
    def test_users_exist(self):
        users = UserRepository().all()

        assert len(users) > 0

    def test_admin_exists(self):
        admin = UserRepository().by_username("admin")

        assert admin is not None
        assert admin.username == "admin"
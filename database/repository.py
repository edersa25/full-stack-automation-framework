from database.queries import get_all_users, get_user


class UserRepository:
    def all(self):
        return get_all_users()

    def by_username(self, username):
        return get_user(username)
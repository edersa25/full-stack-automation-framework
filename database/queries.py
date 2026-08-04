from sqlalchemy import text

from database.connection import engine


def get_all_users():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT * FROM users"))
        return result.fetchall()


def get_user(username):
    with engine.connect() as connection:
        result = connection.execute(
            text(
                "SELECT * FROM users WHERE username = :username"
            ),
            {"username": username},
        )
        return result.fetchone()
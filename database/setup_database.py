from sqlalchemy import text

from database.connection import engine


def create_database():
    with engine.begin() as connection:
        connection.execute(
            text("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY,
                    username TEXT NOT NULL,
                    first_name TEXT,
                    last_name TEXT,
                    email TEXT
                )
            """)
        )

        count = connection.execute(
            text("SELECT COUNT(*) FROM users")
        ).scalar()

        if count == 0:
            connection.execute(
                text("""
                    INSERT INTO users
                    (username, first_name, last_name, email)
                    VALUES
                    ('admin', 'System', 'Administrator', 'admin@test.com'),
                    ('johndoe', 'John', 'Doe', 'john@test.com')
                """)
            )


create_database()
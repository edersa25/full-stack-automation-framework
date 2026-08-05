from sqlalchemy import create_engine

DATABASE_URL = "sqlite:///database/test.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

import database.setup_database
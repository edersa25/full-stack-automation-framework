import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    base_url = os.getenv(
        "BASE_URL",
        "https://www.saucedemo.com/",
    )

    api_base_url = os.getenv(
        "API_BASE_URL",
        "https://dummyjson.com",
    )

    browser = os.getenv("BROWSER", "chrome")

    timeout = int(os.getenv("TIMEOUT", "10"))


settings = Settings()
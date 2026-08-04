import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    base_url = os.getenv("BASE_URL")
    api_base_url = os.getenv("API_BASE_URL")
    browser = os.getenv("BROWSER", "chrome")
    timeout = int(os.getenv("TIMEOUT", 10))


settings = Settings()
import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    UI_BASE_URL: str = "https://www.kinopoisk.ru"
    API_BASE_URL: str = "https://api.poiskkino.dev/v1.5"
    API_TOKEN: str = os.getenv("API_TOKEN", "")
    DEFAULT_TIMEOUT: int = 15


settings = Settings()
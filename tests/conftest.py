from typing import Generator
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.remote.webdriver import WebDriver
from api.kinopoisk_api import KinopoiskApiClient


@pytest.fixture
def driver() -> Generator[WebDriver, None, None]:
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture
def api_client() -> KinopoiskApiClient:
    return KinopoiskApiClient()

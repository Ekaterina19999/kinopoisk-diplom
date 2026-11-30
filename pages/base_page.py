from typing import Tuple

import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import settings


class BasePage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, settings.DEFAULT_TIMEOUT)

    @allure.step("Открыть страницу: {url}")
    def open(self, url: str) -> None:
        self.driver.get(url)

    def find_clickable(self, locator: Tuple[str, str]) -> WebElement:
        return self.wait.until(EC.element_to_be_clickable(locator))

    def find_visible(self, locator: Tuple[str, str]) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_present(self, locator: Tuple[str, str]) -> WebElement:
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Кликнуть по элементу: {locator}")
    def click(self, locator: Tuple[str, str]) -> None:
        self.find_clickable(locator).click()

    @allure.step("JS-клик по элементу: {locator}")
    def js_click(self, locator: Tuple[str, str]) -> None:
        element = self.find_present(locator)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Ввести текст '{text}' в элемент: {locator}")
    def fill(self, locator: Tuple[str, str], text: str) -> None:
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    def wait_url_contains(self, fraction: str) -> bool:
        return self.wait.until(EC.url_contains(fraction))

    def get_current_url(self) -> str:
        return self.driver.current_url

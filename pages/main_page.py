import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from config.settings import settings
from pages.base_page import BasePage


class MainPage(BasePage):
    SEARCH_INPUT = (By.CSS_SELECTOR, "header input[type='text']")
    FIRST_SUGGEST_ITEM = (
        By.CSS_SELECTOR,
        "header [role='listbox'] a[href*='/film/'], header ul a[href*='/film/']",
    )

    @allure.step("Открыть главную страницу")
    def open_main(self) -> None:
        self.open(settings.UI_BASE_URL)

    @allure.step("Ввести в поиск '{query}' и нажать Enter")
    def search_movie_and_submit(self, query: str) -> None:
        self.fill(self.SEARCH_INPUT, query)
        self.find_visible(self.SEARCH_INPUT).send_keys(Keys.ENTER)

    @allure.step("Ввести в поиск '{query}' и выбрать первый фильм из подсказок")
    def search_and_click_first_suggest(self, query: str) -> None:
        self.fill(self.SEARCH_INPUT, query)
        self.js_click(self.FIRST_SUGGEST_ITEM)

    @allure.step("Проверить, что фильм '{title}' отображается в результатах поиска")
    def is_movie_in_search_results(self, title: str) -> bool:
        try:
            result = self.find_visible((By.PARTIAL_LINK_TEXT, title))
            return title.lower() in result.text.lower()
        except TimeoutException:
            return False

from typing import List

import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import settings
from pages.base_page import BasePage


class CatalogPage(BasePage):
    MOVIE_CARDS = (By.CSS_SELECTOR, "a[href*='/film/']")
    RATING_VALUES = (By.CSS_SELECTOR, "span[class*='rating'], div[class*='rating']")

    @allure.step("Открыть каталог фильмов с фильтром (жанр={genre}, год={year})")
    def open_filtered_movies(self, genre: str = "comedy", year: int = 2020) -> None:
        url = f"{settings.UI_BASE_URL}/lists/movies/genre--{genre}/?year={year}"
        self.open(url)

    @allure.step("Открыть каталог фильмов с сортировкой по рейтингу")
    def open_movies_sorted_by_rating(self) -> None:
        url = f"{settings.UI_BASE_URL}/lists/movies/top250/?sort=rating"
        self.open(url)

    @allure.step("Проверить, что в каталоге отображаются карточки фильмов")
    def has_movies_displayed(self) -> bool:
        try:
            WebDriverWait(self.driver, 25).until(
                EC.presence_of_element_located(self.MOVIE_CARDS)
            )
            return len(self.driver.find_elements(*self.MOVIE_CARDS)) > 0
        except TimeoutException:
            return False

    @allure.step("Получить список отображаемых рейтингов фильмов на странице")
    def get_displayed_ratings(self) -> List[float]:
        self.find_present(self.MOVIE_CARDS)
        elements = self.driver.find_elements(*self.RATING_VALUES)
        ratings: List[float] = []
        for el in elements:
            text = el.text.strip().replace(",", ".")
            try:
                value = float(text)
                if 1.0 <= value <= 10.0:
                    ratings.append(value)
            except ValueError:
                continue
        return ratings

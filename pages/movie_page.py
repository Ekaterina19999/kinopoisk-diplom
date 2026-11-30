import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from config.settings import settings
from pages.base_page import BasePage


class MoviePage(BasePage):
    MOVIE_TITLE = (By.TAG_NAME, "h1")
    RATING_BLOCK = (By.CSS_SELECTOR, "a[href*='/votes/'], span[class*='rating']")

    @allure.step("Открыть страницу фильма с ID {movie_id}")
    def open_movie_by_id(self, movie_id: int) -> None:
        self.open(f"{settings.UI_BASE_URL}/film/{movie_id}/")

    @allure.step("Получить заголовок фильма")
    def get_movie_title(self) -> str:
        return self.find_visible(self.MOVIE_TITLE).text

    @allure.step("Проверить отображение блока с рейтингом")
    def is_rating_displayed(self) -> bool:
        try:
            return self.find_visible(self.RATING_BLOCK).is_displayed()
        except TimeoutException:
            return False

    @allure.step("Кликнуть по имени актера '{actor_name}'")
    def click_actor_by_name(self, actor_name: str) -> None:
        locator = (By.XPATH, f"//a[contains(@href, '/name/') and contains(., '{actor_name}')]")
        element = self.find_present(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        self.driver.execute_script("arguments[0].click();", element)

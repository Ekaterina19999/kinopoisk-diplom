import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from pages.main_page import MainPage
from pages.movie_page import MoviePage
from pages.catalog_page import CatalogPage

@pytest.mark.ui
@allure.feature("UI Тестирование Кинопоиска")
class TestKinopoiskUI:

    @allure.title("ТК-01: Поиск фильма по точному названию на кириллице")
    @pytest.mark.parametrize("movie_title", ["Интерстеллар"])
    def test_search_movie_cyrillic(self, driver: WebDriver, movie_title: str) -> None:
        page = MainPage(driver)
        with allure.step("Открыть главную страницу Кинопоиска"):
            page.open_main()
        with allure.step(f"Ввести в поиск '{movie_title}' и нажать Enter"):
            page.search_movie_and_submit(movie_title)
        with allure.step("Проверить наличие фильма в результатах поиска"):
            assert page.is_movie_in_search_results(movie_title)

    @allure.title("ТК-02: Переход в карточку фильма через выпадающие подсказки")
    def test_search_suggest_navigation(self, driver: WebDriver) -> None:
        page = MainPage(driver)
        with allure.step("Открыть главную страницу"):
            page.open_main()
        with allure.step("Ввести 'Matrix' и выбрать первую подсказку"):
            page.search_and_click_first_suggest("Matrix")
        with allure.step("Проверить, что открылась карточка фильма"):
            assert page.wait_url_contains("/film/")

    @allure.title("ТК-03: Фильтрация фильмов по жанру и году выхода")
    def test_filter_movies_by_genre_and_year(self, driver: WebDriver) -> None:
        page = CatalogPage(driver)
        with allure.step("Открыть каталог фильмов с фильтром по жанру 'комедия' и 2020 году"):
            page.open_filtered_movies(genre="comedy", year=2020)
        with allure.step("Проверить, что параметры фильтра применены и карточки отображаются"):
            assert "year=2020" in page.get_current_url()
            assert page.has_movies_displayed()

    @allure.title("ТК-04: Сортировка списка фильмов по рейтингу")
    def test_sort_movies_by_rating(self, driver: WebDriver) -> None:
        page = CatalogPage(driver)
        with allure.step("Открыть список фильмов с сортировкой по рейтингу"):
            page.open_movies_sorted_by_rating()
        with allure.step("Проверить, что список фильмов отображается и отсортирован по убыванию рейтинга"):
            assert page.has_movies_displayed()
            ratings = page.get_displayed_ratings()
            if len(ratings) >= 2:
                assert ratings[0] >= ratings[1]

    @allure.title("ТК-05: Отображение основных метаданных на странице фильма '1+1'")
    def test_movie_card_metadata(self, driver: WebDriver) -> None:
        page = MoviePage(driver)
        with allure.step("Открыть страницу фильма '1+1' (ID 535341)"):
            page.open_movie_by_id(535341)
        with allure.step("Проверить заголовок и наличие блока рейтинга"):
            assert "1+1" in page.get_movie_title()
            assert page.is_rating_displayed()

    @allure.title("ТК-06: Переход в карточку актера из блока «В главных ролях»")
    def test_navigate_to_actor_from_movie(self, driver: WebDriver) -> None:
        page = MoviePage(driver)
        with allure.step("Открыть страницу фильма '1+1'"):
            page.open_movie_by_id(535341)
        with allure.step("Перейти по ссылке актера 'Омар Си'"):
            page.click_actor_by_name("Омар Си")
        with allure.step("Проверить переход на страницу персоны"):
            assert page.wait_url_contains("/name/")

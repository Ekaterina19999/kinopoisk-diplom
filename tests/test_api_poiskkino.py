import allure
import pytest
from api.kinopoisk_api import KinopoiskApiClient

@pytest.mark.api
@allure.feature("API Тестирование ПоискКино")
class TestPoiskKinoAPI:

    @allure.title("API-01: Поиск фильма по названию (позитивный)")
    def test_search_movie_positive(self, api_client: KinopoiskApiClient) -> None:
        with allure.step("Отправить GET запрос на поиск фильма 'Интерстеллар'"):
            response = api_client.search_movie("Интерстеллар")
        with allure.step("Проверить статус 200 и непустой массив docs"):
            assert response.status_code == 200
            body = response.json()
            assert isinstance(body.get("docs"), list)
            assert len(body["docs"]) > 0

    @allure.title("API-02: Получение карточки фильма по ID (позитивный)")
    def test_get_movie_by_id_positive(self, api_client: KinopoiskApiClient) -> None:
        movie_id = 258687
        with allure.step(f"Запросить карточку фильма с ID {movie_id}"):
            response = api_client.get_movie_by_id(movie_id)
        with allure.step("Проверить статус 200 и совпадение ID"):
            assert response.status_code == 200
            body = response.json()
            assert body["id"] == movie_id
            assert body["name"] == "Интерстеллар"

    @allure.title("API-03: Фильтрация фильмов по году и жанру (позитивный)")
    @pytest.mark.parametrize("year,genre", [(2020, "комедия")])
    def test_filter_movies_positive(self, api_client: KinopoiskApiClient, year: int, genre: str) -> None:
        with allure.step(f"Запросить фильмы за {year} год в жанре '{genre}'"):
            response = api_client.filter_movies(year=year, genre=genre, limit=5)
        with allure.step("Проверить статус 200 и соответствие года в выдаче"):
            assert response.status_code == 200
            docs = response.json().get("docs", [])
            assert len(docs) > 0
            for movie in docs:
                assert movie["year"] == year

    @allure.title("API-04: Получение карточки персоны по ID (позитивный)")
    def test_get_person_by_id_positive(self, api_client: KinopoiskApiClient) -> None:
        person_id = 797
        with allure.step(f"Запросить данные актера с ID {person_id}"):
            response = api_client.get_person_by_id(person_id)
        with allure.step("Проверить статус 200 и имя актера"):
            assert response.status_code == 200
            body = response.json()
            assert body["id"] == person_id
            assert isinstance(body["name"], str) and len(body["name"]) > 0

    @allure.title("API-05: Запрос с невалидным токеном (негативный)")
    def test_invalid_token_negative(self) -> None:
        bad_client = KinopoiskApiClient(token="invalid_token_00000")
        with allure.step("Отправить запрос с неверным X-API-KEY"):
            response = bad_client.get_movie_by_id(258687)
        with allure.step("Проверить отказ в доступе (401 или 403)"):
            assert response.status_code in (401, 403)

    @allure.title("API-06: Запрос карточки с несуществующим ID (негативный)")
    def test_nonexistent_movie_id_negative(self, api_client: KinopoiskApiClient) -> None:
        with allure.step("Запросить фильм с несуществующим ID 99999999999"):
            response = api_client.get_movie_by_id(99999999999)
        with allure.step("Проверить статус ошибки клиента (400 или 404)"):
            assert response.status_code in (400, 404)

from typing import Any, Dict, Optional
import allure
import requests
from config.settings import settings


class KinopoiskApiClient:
    def __init__(self, token: Optional[str] = None) -> None:
        self.base_url: str = settings.API_BASE_URL
        self.token: str = token if token is not None else settings.API_TOKEN
        self.timeout: int = settings.DEFAULT_TIMEOUT

    def _get_headers(self) -> Dict[str, str]:
        return {"X-API-KEY": self.token, "Accept": "application/json"}

    @allure.step("API: Поиск фильма по запросу '{query}'")
    def search_movie(self, query: str, page: int = 1, limit: int = 10) -> requests.Response:
        params: Dict[str, Any] = {"page": page, "limit": limit, "query": query}
        return requests.get(
            f"{self.base_url}/movie/search",
            headers=self._get_headers(),
            params=params,
            timeout=self.timeout,
        )

    @allure.step("API: Получение фильма по ID {movie_id}")
    def get_movie_by_id(self, movie_id: int) -> requests.Response:
        return requests.get(
            f"{self.base_url}/movie/{movie_id}",
            headers=self._get_headers(),
            timeout=self.timeout,
        )

    @allure.step("API: Фильтрация фильмов (год={year}, жанр='{genre}')")
    def filter_movies(self, year: int, genre: str, limit: int = 5) -> requests.Response:
        params: Dict[str, Any] = {
            "page": 1,
            "limit": limit,
            "year": year,
            "genres.name": genre,
        }
        return requests.get(
            f"{self.base_url}/movie",
            headers=self._get_headers(),
            params=params,
            timeout=self.timeout,
        )

    @allure.step("API: Получение персоны по ID {person_id}")
    def get_person_by_id(self, person_id: int) -> requests.Response:
        return requests.get(
            f"{self.base_url}/person/{person_id}",
            headers=self._get_headers(),
            timeout=self.timeout,
        )

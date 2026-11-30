@'
# Дипломный проект по автоматизации тестирования: Кинопоиск & ПоискКино API

Проект содержит набор автоматизированных UI-тестов для веб-интерфейса **Кинопоиск** (`https://kinopoisk.ru`) и API-тестов для REST API **ПоискКино** (`https://poiskkino.dev`).

## Стек технологий
* **Язык:** Python 3.10+
* **Тестовый фреймворк:** Pytest
* **UI-автоматизация:** Selenium WebDriver (паттерн Page Object, явные ожидания `WebDriverWait`)
* **API-автоматизация:** Requests
* **Отчетность:** Allure Framework

## Структура проекта
```text
├── config/
│   └── settings.py           # Конфигурация базовых URL, таймаутов и токена
├── pages/
│   ├── base_page.py          # Базовый класс Page Object с общими методами
│   ├── main_page.py          # Главная страница (поиск и подсказки)
│   ├── movie_page.py         # Детальная карточка фильма и переход к актеру
│   └── catalog_page.py       # Страница каталога фильмов
├── api/
│   └── kinopoisk_api.py      # Клиент для запросов к REST API
├── tests/
│   ├── conftest.py           # Фикстуры WebDriver и API-клиента
│   ├── test_ui_kinopoisk.py  # Набор UI-автотестов (6git status сценариев)
│   └── test_api_poiskkino.py # Набор API-автотестов (6 сценариев)
├── .env.example              # Шаблон файла переменных окружения
├── .gitignore                # Исключения для Git
├── pytest.ini                # Конфигурация Pytest (пути импорта)
├── requirements.txt          # Список зависимостей проекта
└── README.md                 # Описание проекта и инструкция по запуску
```

## Установка и настройка

1. Клонируйте репозиторий и перейдите в директорию проекта:
   ```bash
   git clone <https://github.com/Ekaterina19999/kinopoisk-diplom.git>
   cd kinopoisk-diplom
   ```

2. Создайте и активируйте виртуальное окружение:
   ```bash
   python -m venv .venv
   # Для Windows:
   .venv\Scripts\activate
   # Для macOS/Linux:
   source .venv/bin/activate
   ```

3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

4. Создайте файл `.env` на основе `.env.example` и укажите ваш API-токен (получить бесплатный ключ можно в Telegram-боте `@poiskkinodev_bot`):
   ```env
   API_TOKEN=ваш_токен_доступа
   ```

## Запуск тестов

* **Запуск всех тестов (UI + API):**
  ```bash
  pytest -v
  ```

* **Запуск только UI-тестов:**
  ```bash
  pytest -v tests/test_ui_kinopoisk.py
  ```

* **Запуск только API-тестов:**
  ```bash
  pytest -v tests/test_api_poiskkino.py
  ```

* **Запуск тестов с формированием данных для отчета Allure:**
  ```bash
  pytest -v --alluredir=allure-results
  allure serve allure-results
  ```
'@ | Out-File -FilePath README.md -Encoding utf8
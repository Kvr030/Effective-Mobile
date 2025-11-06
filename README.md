# Effective Mobile UI Automation Tests

Автоматизация тестирования главной страницы [effective-mobile.ru](https://effective-mobile.ru)

##  Технологический стек
- Python 3.10
- Playwright 1.55.0
- Pytest 8.4.2
- Allure Framework
- Docker

##  Структура проекта
effective-mobile-tests/
├── pages/ # Page Object модели
├── tests/ # Тестовые сценарии
├── conftest.py # Фикстуры pytest
├── pytest.ini # Конфигурация pytest
├── requirements.txt # Зависимости
├── Dockerfile # Docker конфигурация
└── README.md # Документация

## Тестовое покрытие

✅ Навигация через логотип → /#main

✅ Раздел "О нас" → /#about

✅ Раздел "Услуги" → /#moreinfo

✅ Раздел "Проекты" → /#cases

✅ Раздел "Отзывы" → /#Reviews

✅ Раздел "Контакты" → /#contacts

## Быстрый старт

## Локальная установка

    # Установка зависимостей
    pip install -r requirements.txt
    
    # Установка браузеров Playwright  
    playwright install chromium
    
    # Запуск тестов
    pytest --alluredir=allure-results
    
    # Просмотр отчета
    allure serve allure-results

## Запуск в Docker
    
    # Сборка образа
    docker build -t effective-mobile-tests .
    
    # Запуск тестов
    docker run -v $(pwd)/allure-results:/app/allure-results effective-mobile-tests
    
    # Просмотр отчета после выполнения
    allure serve allure-results

## Маркеры тестов

    # Все тесты
    pytest
    
    # Только регрессионные тесты
    pytest -m regression
    
    # Тесты с видимым браузером
    pytest --headed

## Генерация отчетов
Отчеты Allure содержат:
Детальные шаги выполнения
Время выполнения
Статусы тестов
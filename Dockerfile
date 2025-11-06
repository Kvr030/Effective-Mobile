FROM python:3.10-slim

# Устанавливаем системные зависимости для Playwright
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Копируем и устанавливаем Python зависимости
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Устанавливаем браузеры Playwright
RUN playwright install chromium
RUN playwright install-deps

# Копируем исходный код
COPY . .

# Создаем директорию для отчетов
RUN mkdir -p allure-results

# Запускаем тесты
CMD ["pytest", "--alluredir=allure-results"]
# Sauce Demo Automation Tests

Automated tests for https://www.saucedemo.com using Python + Playwright + Pytest

## Tech Stack
- Python 3.10
- Pytest
- Playwright
- Allure Reports
- Docker

## Project Structure
sauce-demo-tests/
├── pages/ # Page Object models
│ └── login_page.py
├── tests/ # Test cases
│ └── test_login.py
├── conftest.py # Pytest fixtures
├── requirements.txt # Dependencies
├── Dockerfile # Docker configuration
└── README.md

## Local Setup

1. **Clone repository**
```bash
git clone <repository-url>
cd sauce-demo-tests

python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# OR
.venv\Scripts\activate     # Windows

pip install -r requirements.txt
playwright install

# Run all tests
pytest

# Run with visible browser
pytest --headed

# Run with Allure reports
pytest --alluredir=allure-results
allure serve allure-results

# Run specific test
pytest tests/test_login.py::TestLogin::test_successful_login_standard_user -v

# Build image
docker build -t sauce-demo-tests .

# Run tests in container
docker run --rm sauce-demo-tests

# Run with volume for reports
docker run --rm -v $(pwd)/allure-results:/app/allure-results sauce-demo-tests
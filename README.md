Full Stack QA Automation Framework

A full-stack QA Automation Framework built with Python, Pytest, Selenium, API Testing, Database Testing, and the Page Object Model (POM). This project demonstrates UI, API, database, and end-to-end automation testing practices commonly used in modern QA teams.

Features

UI Automation with Selenium WebDriver
API Testing using Requests
Database validation
End-to-End testing
Page Object Model (POM)
Pytest test framework
HTML test reports
Environment variable support with .env
GitHub-ready project structure
Easily extendable framework

Technologies

Python
Pytest
Selenium WebDriver
Requests
MySQL
SQL
webdriver-manager
python-dotenv
Git
GitHub

Project Structure

full-stack-automation-framework/
│
├── api/
├── config/
├── data/
├── database/
├── logs/
├── pages/
├── reports/
├── screenshots/
├── sql/
├── tests/
│   ├── api/
│   ├── database/
│   ├── e2e/
│   └── ui/
├── utils/
│
├── conftest.py
├── pytest.ini
├── Pipfile
├── README.md
└── .env.example

Installation

Clone the repository:

git clone https://github.com/edersa25/full-stack-automation-framework.git

Navigate into the project:

cd full-stack-automation-framework

Install dependencies:

pip install pipenv

pipenv install

Activate the virtual environment:

pipenv shell

Environment Variables

Create a .env file in the project root.

Example:

BASE_URL=https://demo.opencart.com/

API_BASE_URL=https://fakestoreapi.com

BROWSER=chrome

TIMEOUT=10

DB_HOST=localhost
DB_PORT=3306
DB_NAME=qa_automation_framework
DB_USER=root
DB_PASSWORD=Your_Password_Here

Running Tests

Run every test:

python -m pipenv run pytest

Run UI tests:

python -m pipenv run pytest -m ui

Run API tests:

python -m pipenv run pytest -m api

Run database tests:

python -m pipenv run pytest -m database

Run end-to-end tests:

python -m pipenv run pytest -m e2e

Generate HTML report:

python -m pipenv run pytest --html=reports/report.html --self-contained-html

Current Test Coverage

UI Tests
API Tests
Database Tests
End-to-End Tests

Future Improvements

Cross-browser execution
Parallel execution
Docker support
CI/CD with GitHub Actions
Allure reporting
Additional API coverage
Expanded database validations

Author

Eder Sanchez-Zepeda

GitHub:

https://github.com/edersa25

Project:

https://github.com/edersa25/full-stack-automation-framework
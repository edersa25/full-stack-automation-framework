Full Stack QA Automation Framework

A Python-based QA Automation Framework that demonstrates UI, API, and Database testing using industry-standard tools and best practices.

This project was built to showcase the skills expected from an entry-level QA Automation Engineer, including test automation, API validation, database verification, reporting, and continuous integration.

Features

UI Automation with Selenium
API Testing with Requests
Database Testing with SQLAlchemy and SQLite
Pytest Test Framework
HTML Test Reports
Environment Variable Configuration
Page Object Model (POM)
Repository Pattern for Database Access
GitHub Actions Continuous Integration

Tech Stack

Python 3.12
Selenium
Pytest
Requests
SQLAlchemy
SQLite
Pipenv
GitHub Actions

Project Structure

full-stack-automation-framework/
│
├── api/
├── config/
├── database/
├── pages/
├── reports/
├── screenshots/
├── tests/
│   ├── api/
│   ├── database/
│   └── ui/
├── utils/
├── .github/
│   └── workflows/
├── .env.example
├── Pipfile
├── pytest.ini
└── README.md

Installation

Clone the repository.

git clone https://github.com/edersa25/full-stack-automation-framework.git

Move into the project.

cd full-stack-automation-framework

Install dependencies.

pipenv install

Activate the virtual environment.

pipenv shell

Environment Variables

Create a .env file in the project root.

Example:

BASE_URL=https://www.saucedemo.com
API_BASE_URL=https://dummyjson.com
BROWSER=chrome
TIMEOUT=10

Running Tests

Run all tests.

pipenv run pytest

Run UI tests.

pipenv run pytest tests/ui

Run API tests.

pipenv run pytest tests/api

Run Database tests.

pipenv run pytest tests/database

Test Reports

Generate an HTML report.

pipenv run pytest --html=reports/report.html

The report will be saved in the reports directory.

Test Coverage

UI Tests

Login validation
Successful login
Invalid login
Navigation
Logout

API Tests

Get Products
Get Users

Database Tests

Verify users exist
Verify admin user exists

Continuous Integration

GitHub Actions automatically runs the test suite whenever code is pushed to the repository.

The workflow executes:

UI Tests
API Tests
Database Tests

Design Patterns

This framework follows several common automation design patterns.

Page Object Model (POM)
Repository Pattern
Reusable API Client
Configuration Management
Test Isolation

Skills Demonstrated

Test Automation
UI Automation
API Testing
Database Validation
SQL Queries
Selenium WebDriver
SQLAlchemy
SQLite
Python
Requests
Pytest
Continuous Integration
GitHub Actions
HTML Reporting

Future Improvements

Parallel Test Execution
Allure Reporting
Docker Support
API Schema Validation
Data-Driven Testing
Cross-Browser Testing

Author

Eder Sanchez-Zepeda

GitHub:

https://github.com/edersa25

Project:

https://github.com/edersa25/full-stack-automation-framework
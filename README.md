# 🧪 E2E Web API Playwright – Login Tests Automation

A sample project demonstrating automated login and authentication testing using **Python, Pytest, and Playwright**, with both backend and frontend testing approaches.

The project focuses on End-to-End (E2E) test automation, combining API requests and browser interactions to validate authentication workflows, session management, and access control.

**Target Application:** [Practice Expand Testing](https://practice.expandtesting.com/)

---

## 🚀 Technologies and Tools

| Component | Technology |
|---|---|
| Programming Language | Python |
| Test Automation Framework | Pytest |
| Backend Testing | Playwright APIRequestContext |
| Frontend Testing | Playwright |
| UI Design Pattern | Page Object Model (POM) |
| HTML Parsing | lxml |
| Test Reports | pytest-html |
| Logging | Python Logging |

---

## 📂 Project Structure

Below is the organization of the project's main directories and files:

```text
e2e_web_api_playwright/
│
├── reports/                 # HTML test execution reports
│
├── src/
│   ├── backend/
│   │   └── auth_client.py   # Backend authentication client
│   │
│   └── frontend/
│       └── pages.py         # Page Object Model implementation
│
├── tests/
│   ├── test_login_backend.py   # Backend authentication tests
│   └── test_login_frontend.py  # Frontend authentication tests
│
├── .gitignore               # Git ignore file
├── conftest.py              # Shared fixtures and test configuration
├── pytest.ini               # Pytest settings and markers
├── README.md                # Project documentation
└── requirements.txt         # Python dependencies
```

### Architecture Overview

The project separates backend and frontend testing responsibilities:

- **Backend:** Uses Playwright's `APIRequestContext` to perform HTTP authentication requests and validate session behavior.
- **Frontend:** Uses Playwright browser automation with the Page Object Model (POM) design pattern.
- **Shared Configuration:** Centralizes fixtures, credentials, application URLs, and test execution settings through Pytest.

---

## ⚙️ Installation and Setup

### Prerequisites

- Python installed.
- Git installed.
- Google Chrome, Mozilla Firefox, or another supported Playwright browser.
- The application under test must be accessible through the configured `APP_BASE_URL`.



### Clone the repository

```bash
git clone [https://github.com/glberton/e2e_web_api_playwright.git](https://github.com/glberton/e2e_web_api_playwright.git)
```

### Create and activate a virtual environment

For Windows using Git Bash:

```bash
python -m venv .venv
source .venv/Scripts/activate
```

For Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Install Playwright browsers

```bash
playwright install
```

---

## 💻 Test Execution

The project provides a custom Pytest CLI argument called `--test_type` to control which test suites are executed.

Supported values:

- `Backend`: Executes backend authentication tests.
- `Frontend`: Executes frontend UI tests.
- `All`: Executes all available test suites (default).

### Run all test suites

```bash
pytest
```

Alternatively:

```bash
pytest --test_type All
```

### Run a specific test suite

Backend tests:

```bash
pytest --test_type Backend
```

Frontend tests:

```bash
pytest --test_type Frontend
```

### Run a specific test file

Backend:

```bash
pytest tests/test_login_backend.py
```

Frontend:

```bash
pytest tests/test_login_frontend.py
```

### Run a specific test case

Pytest also allows executing individual test functions using `-k`:

```bash
pytest -k valid_login
```

Example:

```bash
pytest --test_type Backend -k logout
```

### Configure execution parameters

The application URL and authentication credentials can be overridden through command-line arguments.

```bash
pytest \
    --app_base_url="https://practice.expandtesting.com" \
    --username="practice" \
    --password="SuperSecretPassword!" \
    --test_type=Backend
```

Supported CLI arguments:

| Argument | Description |
|---|---|
| `--app_base_url` | Base URL of the application under test |
| `--username` | Username used for authentication tests |
| `--password` | Password used for authentication tests |
| `--test_type` | Test suite selection: Backend, Frontend or All |
| `--browser` | Browser selection: chromium, firefox or webkit |
| `--headed` | The browser is displayed while tests are being executed. |

---

## 🌎 Environment Variables

The project supports environment variables for external configuration.

| Variable | Description |
|---|---|
| `APP_BASE_URL` | Base URL of the application under test |
| `TEST_USERNAME` | Username used for authentication tests |
| `TEST_PASSWORD` | Password used for authentication tests |

### Configure environment variables (Unix-like shell syntax)

```bash
export APP_BASE_URL="https://practice.expandtesting.com"
export TEST_USERNAME="practice"
export TEST_PASSWORD="SuperSecretPassword!"
```

Execute the tests:

```bash
pytest
```

Environment variables can also be defined inline:

```bash
APP_BASE_URL="https://practice.expandtesting.com" 
TEST_USERNAME="practice" \
TEST_PASSWORD="SuperSecretPassword!" \
pytest --test_type=Backend  --browser firefox --headed
```

### Configuration precedence

When the same configuration value is defined in multiple places, the command-line argument takes priority over the environment variable, which takes priority over the project's default value.

For sensitive information, such as passwords, prefer environment variables rather than hardcoding credentials in test files or committing them to the repository.

---

## 📊 Test Reports

The project uses **pytest-html** to generate self-contained HTML test execution reports and **pytest-playwright** to generate screenshots of failed tests.

Reports are automatically stored in the `reports/` directory and artifacts are stored in the `reports/playwright-artifacts/` directory.

Each report filename includes the selected test suite and execution timestamp.

Example:

```text
reports/
├── playwright-artifacts/
│   └── tests..../
│        └── test-failed-1.png
├── tests_report_All_2026-11-25_18-30-00.html
├── tests_report_Backend_2026-11-25_18-35-00.html
└── tests_report_Frontend_2026-11-25_18-40-00.html
```

### Report contents

The generated HTML reports include:

- Test execution summary.
- Passed, failed, and skipped test results.
- Execution details and captured logging output.

Reports are configured as self-contained HTML files, making them easy to share and review without requiring separate report assets.

To review the results, simply open the generated `.html` file in a web browser.

---

## 🧪 Test Scenarios

The project currently implements eight automated test functions covering authentication workflows through backend and frontend testing.

### Backend Authentication Tests

| Test Scenario | Description |
|---|---|
| Valid Login | Verifies successful authentication and confirmation message |
| Authenticated Access | Validates access to the protected `/secure` endpoint |
| Logout | Verifies session invalidation and authentication requirements |
| Invalid Credentials | Validates rejection of invalid usernames and passwords |

### Frontend Authentication Tests

| Test Scenario | Description |
|---|---|
| Valid Login | Verifies successful login and navigation to the secure area |
| Logout | Validates logout functionality and redirection to the login page |
| Unauthenticated Access | Ensures unauthenticated users cannot access the protected page |
| Invalid Credentials | Verifies appropriate error messages for invalid usernames and passwords |

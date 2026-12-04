import logging
import os
from datetime import datetime

import pytest
from playwright.sync_api import APIRequestContext, Playwright

logger = logging.getLogger(__name__)

DEFAULT_APP_BASE_URL = os.getenv("APP_BASE_URL", "https://practice.expandtesting.com")
DEFAULT_USERNAME = os.getenv("TEST_USERNAME", "practice")
DEFAULT_PASSWORD = os.getenv("TEST_PASSWORD", "SuperSecretPassword!")
DEFAULT_TEST_TYPE = "All"


# CLI options
def pytest_addoption(parser):
    parser.addoption("--app_base_url", action="store", default=DEFAULT_APP_BASE_URL, help="Target application base URL")
    parser.addoption("--username", action="store", default=DEFAULT_USERNAME, help="Username for authentication")
    parser.addoption("--password", action="store", default=DEFAULT_PASSWORD, help="Password for authentication")
    parser.addoption("--test_type", action="store", default=DEFAULT_TEST_TYPE, choices=["Backend", "Frontend", "All"],
                      help="Test suite filter label: Backend, Frontend, or All")


def pytest_configure(config):
    os.makedirs("reports", exist_ok=True)
    test_type = config.getoption('--test_type')
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    config.option.htmlpath = f"reports/tests_report_{test_type}_{timestamp}.html"


# OK, this could be replaced by '-m' option at CLI pytest command  ;-)
def pytest_collection_modifyitems(config, items):
    test_type = config.getoption("--test_type")
    if test_type == "All":
        return

    target_marker = test_type.lower()  # "backend" ou "frontend"
    selected = []
    deselected = []

    for item in items:
        if target_marker in item.keywords:
            selected.append(item)
        else:
            deselected.append(item)

    if deselected:
        config.hook.pytest_deselected(items=deselected)
        items[:] = selected


@pytest.fixture(autouse=True)
def block_ads(page):
    # Bloqueia scripts e requisições comuns de redes de anúncios
    ad_patterns = ["**/*googlesyndication*", "**/*doubleclick*", "**/*adservice*"]
    for pattern in ad_patterns:
        page.route(pattern, lambda route: route.abort())


@pytest.fixture(scope="session")
def app_base_url(request):
    return request.config.getoption("--app_base_url").rstrip("/")


@pytest.fixture(scope="session")
def credentials(request):
    username = request.config.getoption("--username")
    password = request.config.getoption("--password")
    logger.info(f"Credentials loaded for user: '{username}' (Password provided: {bool(password)})")
    return {"username": username, "password": password}


@pytest.fixture(scope="session")
def endpoints(app_base_url):
    return {
        "base": app_base_url,
        "authenticate": f"{app_base_url}/authenticate",
        "login": f"{app_base_url}/login",
        "secure": f"{app_base_url}/secure",
        "logout": f"{app_base_url}/logout",
    }


@pytest.fixture(scope='session')
def api_request_context(playwright: Playwright, app_base_url: str) -> APIRequestContext:
    request_context = playwright.request.new_context(base_url=app_base_url, ignore_https_errors=True)
    yield request_context
    request_context.dispose()

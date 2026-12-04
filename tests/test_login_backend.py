import logging

import pytest
from playwright.sync_api import APIRequestContext

from src.backend.auth_client import PlaywrightAuthClient

logger = logging.getLogger(__name__)


@pytest.fixture
def auth_client(api_request_context: APIRequestContext, app_base_url: str) -> PlaywrightAuthClient:
    return PlaywrightAuthClient(api_request_context=api_request_context, base_url=app_base_url)


@pytest.mark.backend
class TestAuthenticationBackend:
    """API and session-cookie authentication test suite using Playwright APIRequestContext."""

    def test_valid_login_sets_session_cookie(self, auth_client: PlaywrightAuthClient, credentials: dict):
        logger.info('Verifying valid login sets session cookies and returns success message.')
        response = auth_client.login(credentials['username'], credentials['password'])

        assert response.status in (200, 302), f'Unexpected status code: {response.status}'
        assert auth_client.extract_flash_message(response) == PlaywrightAuthClient.LOGIN_SUCCESS_MESSAGE

        assert response.ok, 'Expected response to be successfully after login.'

        auth_client.logout()

    def test_authenticated_user_can_access_secure_area(self, auth_client: PlaywrightAuthClient, credentials: dict):
        logger.info('Verifying authenticated session can access protected /secure endpoint.')
        auth_client.login(credentials['username'], credentials['password'])

        response = auth_client.get_secure_page()
        assert response.status == 200
        assert auth_client.has_logout_button(response), 'Logout button not found on secure page'

        auth_client.logout()

    def test_logout_invalidates_session_access(self, auth_client: PlaywrightAuthClient, credentials: dict):
        logger.info('Verifying /secure endpoint redirects and requires login after logout')
        auth_client.login(credentials['username'], credentials['password'])

        logout_response = auth_client.logout()
        assert logout_response.status in (200, 302)

        secure_response = auth_client.get_secure_page()
        assert secure_response.status in (200, 302)
        assert auth_client.extract_flash_message(secure_response) == PlaywrightAuthClient.LOGOUT_REQUIRED_MESSAGE

    def test_invalid_credentials_rejected(self, auth_client: PlaywrightAuthClient, credentials: dict):
        logger.info('Verifying login fails with invalid user and password')
        response = auth_client.login('invalid_user', 'wrong_password')
        assert response.status in (200, 401)
        assert auth_client.extract_flash_message(response) == PlaywrightAuthClient.LOGIN_INVALID_USERNAME_MESSAGE

        logger.info('Verifying login fails with invalid password')
        response = auth_client.login(credentials['username'], 'wrong_password')
        assert response.status in (200, 401)
        assert auth_client.extract_flash_message(response) == PlaywrightAuthClient.LOGIN_INVALID_PASSWORD_MESSAGE

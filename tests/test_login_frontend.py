import logging

import pytest
from playwright.sync_api import Page, expect

from src.frontend.pages import LoginPage, SecurePage

logger = logging.getLogger(__name__)


@pytest.mark.frontend
class TestAuthenticationFrontend:
    """End-to-End UI authentication test suite using Page Object Model."""

    def test_valid_login_redirects_to_secure_area(self, page: Page, app_base_url: str, credentials: dict):
        logger.info('Verifying valid login redirects to secure area')
        login_page = LoginPage(page, app_base_url)
        login_page.navigate()
        expect(page).to_have_title(LoginPage.PAGE_TITLE)

        login_page.login(credentials['username'], credentials['password'])

        expect(page).to_have_title(SecurePage.PAGE_TITLE)
        expect(login_page.flash_alert).to_contain_text(LoginPage.LOGIN_SUCCESS_MESSAGE)

    def test_logout_redirects_back_to_login_page(self, page: Page, app_base_url: str, credentials: dict):
        logger.info('Verifying logout redirects to login page')
        login_page = LoginPage(page, app_base_url)
        secure_page = SecurePage(page, app_base_url)

        login_page.navigate()
        login_page.login(credentials['username'], credentials['password'])
        expect(page).to_have_title(SecurePage.PAGE_TITLE)

        secure_page.logout()

        expect(page).to_have_title(LoginPage.PAGE_TITLE)
        expect(login_page.flash_alert).to_contain_text('You logged out of the secure area!')

    def test_unauthenticated_access_to_secure_page_is_blocked(self, page: Page, app_base_url: str):
        logger.info('Verifying unauthenticated access to /secure is blocked')
        secure_page = SecurePage(page, app_base_url)
        secure_page.navigate()

        expect(page).to_have_title(LoginPage.PAGE_TITLE)
        expect(secure_page.flash_alert).to_contain_text(LoginPage.LOGOUT_REQUIRED_MESSAGE)

    def test_invalid_credentials_rejected(self, page: Page, app_base_url: str, credentials: dict):
        logger.info('Verifying invalid credentials are rejected')
        login_page = LoginPage(page, app_base_url)
        login_page.navigate()

        logger.info('Verifying invalid username is rejected')
        login_page.login('invalid_user', 'wrong_password')
        expect(page).to_have_title(LoginPage.PAGE_TITLE)
        expect(login_page.flash_alert).to_contain_text(LoginPage.LOGIN_INVALID_USERNAME_MESSAGE)

        logger.info('Verifying invalid password is rejected')
        login_page.login(credentials['username'], 'wrong_password')
        expect(page).to_have_title(LoginPage.PAGE_TITLE)
        expect(login_page.flash_alert).to_contain_text(LoginPage.LOGIN_INVALID_PASSWORD_MESSAGE)

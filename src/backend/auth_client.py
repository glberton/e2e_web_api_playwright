import logging

from lxml import html
from playwright.sync_api import APIRequestContext, APIResponse

logger = logging.getLogger(__name__)


class PlaywrightAuthClient:
    """HTTP Client for handling authentication via Playwright APIRequestContext."""

    LOGIN_SUCCESS_MESSAGE = "You logged into a secure area!"
    LOGOUT_REQUIRED_MESSAGE = "You must login to view the secure area!"
    LOGIN_INVALID_USERNAME_MESSAGE = 'Your username is invalid!'
    LOGIN_INVALID_PASSWORD_MESSAGE = 'Your password is invalid!'

    def __init__(self, api_request_context: APIRequestContext, base_url: str) -> None:
        self.request = api_request_context
        self.base_url = base_url.rstrip("/")

    def login(self, username: str, password: str) -> APIResponse:
        url = f"{self.base_url}/authenticate"
        logger.info(f"Sending POST authentication request via Playwright to {url} for user '{username}'")
        response = self.request.post(url=url, form={"username": username, "password": password})
        return response

    def get_secure_page(self) -> APIResponse:
        url = f"{self.base_url}/secure"
        logger.info(f"Sending GET request via Playwright to protected endpoint {url}")
        response = self.request.get(url=url)
        return response

    def logout(self) -> APIResponse:
        url = f"{self.base_url}/logout"
        logger.info(f"Sending GET logout request via Playwright to {url}")
        response = self.request.get(url=url)
        return response

    @staticmethod
    def extract_flash_message(response: APIResponse) -> str | None:
        response_html = html.fromstring(response.text())
        messages = response_html.xpath('//*[@id="flash"]/b/text()')

        if messages:
            return messages[0].strip()
        else:
            logger.warning("Flash message element not found in response HTML")
            return None

    @staticmethod
    def has_logout_button(response: APIResponse) -> bool:
        response_html = html.fromstring(response.text())
        logout_button = response_html.xpath('//*[@class="icon-2x icon-signout"]/text()')
        has_button = bool(logout_button and logout_button[0].strip() == 'Logout')
        return has_button

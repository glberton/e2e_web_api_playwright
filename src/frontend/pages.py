import logging

from playwright.sync_api import Locator, Page

logger = logging.getLogger(__name__)


class BasePage:
    """Base Page Object containing shared navigation and common UI elements."""

    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url.rstrip('/')
        self.flash_alert: Locator = page.locator('#flash')

    def open(self, path: str = '') -> None:
        target_url = f"{self.base_url}/{path.lstrip('/')}"
        logger.info(f'Navigating to {target_url}')
        self.page.goto(target_url)


class LoginPage(BasePage):
    """Page Object for the /login authentication view."""

    PAGE_TITLE = 'Test Login Page for Automation Testing Practice'
    LOGIN_SUCCESS_MESSAGE = 'You logged into a secure area!'
    LOGIN_INVALID_USERNAME_MESSAGE = 'Your username is invalid!'
    LOGIN_INVALID_PASSWORD_MESSAGE = 'Your password is invalid!'
    LOGOUT_REQUIRED_MESSAGE = 'You must login to view the secure area!'

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)
        self.username_input: Locator = page.get_by_role('textbox', name='Username')
        self.password_input: Locator = page.get_by_role('textbox', name='Password')
        self.login_button: Locator = page.get_by_role('button', name='Login')

    def navigate(self) -> None:
        self.open('/login')

    def login(self, username: str, password: str) -> None:
        logger.info(f'Submitting login form for user "{username}"')
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()


class SecurePage(BasePage):
    """Page Object for the /secure authenticated area."""

    PAGE_TITLE = 'Secure Page page for Automation Testing Practice'

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)
        self.logout_button: Locator = page.get_by_role('link', name='Logout')

    def navigate(self) -> None:
        self.open('/secure')

    def logout(self) -> None:
        logger.info('Clicking Logout button')
        self.logout_button.click()

import pytest
from playwright.sync_api import Page
from login_page import LoginPage
 
@pytest.fixture
def da_dang_nhap(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
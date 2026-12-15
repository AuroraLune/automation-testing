from playwright.sync_api import Page, expect
from login_page import LoginPage
import pytest
 
def test_login_thanh_cong(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

def test_login_sai_mat_khau(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "sai_mat_khau")

    #expect(page.locator('[data-test="error"]')).to_be_visible()
    expect(login_page.error).to_be_visible()

def test_login_de_trong_username(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("", "secret_sauce")

    expect(login_page.error).to_contain_text("Username is required")

def test_login_de_trong_password(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "")

    expect(login_page.error).to_contain_text("Password is required")
    #expect(page.get_by_text("Password is required")).to_be_visible()

def test_login_tai_khoan_bi_khoa(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")

    expect(login_page.error).to_contain_text("locked out")

#Gom 4 trường hợp trên chạy 1 lần
@pytest.mark.parametrize("user, pw, error", [
                         ("", "secret_sauce", "Username is required"),
                         ("standard_user", "", "Password is required"),
                         ("locked_out_user", "secret_sauce", "locked out"),
                         ("standard_user", "sai_mat_khau", "do not match")
                         ])

def test_login_that_bai(page: Page, user, pw, error):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(user, pw)

    expect(login_page.error).to_contain_text(error)
    #expect(page.get_by_text(error)).to_be_visible()







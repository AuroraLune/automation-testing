from playwright.sync_api import Page
#POM
class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.locator('[data-test="username"]')
        self.password = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.error = page.locator('[data-test="error"]')

    def open(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self, user, pw):
        self.username.fill(user)
        self.password.fill(pw)
        self.login_button.click()
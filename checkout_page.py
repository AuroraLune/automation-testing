from playwright.sync_api import Page

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.locator('[data-test="firstName"]')
        self.last_name = page.locator('[data-test="lastName"]')
        self.postal_code = page.locator('[data-test="postalCode"]')
        self.continue_button = page.locator('[data-test="continue"]')
        self.finish_button = page.locator('[data-test="finish"]')
        self.checkout_complete_container = page.locator('[data-test="checkout-complete-container"]')
        self.error = page.locator('[data-test="error"]')

    def fill_info(self, first, last, postal):
        self.first_name.fill(first) 
        self.last_name.fill(last) 
        self.postal_code.fill(postal)
        self.continue_button.click()

    def finish_order(self):
        self.finish_button.click()


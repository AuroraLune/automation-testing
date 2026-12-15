from playwright.sync_api import Page, expect

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.items = page.locator(".cart_item")
        self.remove_backpack_button = page.locator('[data-test="remove-sauce-labs-backpack"]')
        self.checkout_button = page.locator('[data-test="checkout"]')

    def remove_backpack_from_cart(self):
        self.remove_backpack_button.click()

    def start_checkout(self):
        self.checkout_button.click()

from playwright.sync_api import Page, expect

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page  
        self.add_backpack_button = page.locator('[data-test="add-to-cart-sauce-labs-backpack"]')
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')
        self.add_tshirt_button = page.locator('[data-test="add-to-cart-sauce-labs-bolt-t-shirt"]')
        self.sort_dropdown = page.locator('[data-test="product-sort-container"]') #
        self.item_prices = page.locator('[data-test="inventory-item-price"]') #

    def add_backpack_to_cart(self):
        self.add_backpack_button.click()

    def add_tshirt_to_cart(self):
        self.add_tshirt_button.click()

    def open_cart(self):
        self.cart_link.click()

    def sort_by(self, value):
        self.sort_dropdown.select_option(value)

    def get_prices(self):
        price_strings = self.item_prices.all_text_contents() # list[str]
        return [float(ps.replace("$", "")) for ps in price_strings] # list[float]

    
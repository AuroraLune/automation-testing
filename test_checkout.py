from playwright.sync_api import Page, expect
from inventory_page import InventoryPage
from cart_page import CartPage
from checkout_page import CheckoutPage

def test_checkout_thanh_cong(page: Page, da_dang_nhap):
    inventory_page = InventoryPage(page)
    inventory_page.add_backpack_to_cart()
    inventory_page.open_cart()

    cart_page = CartPage(page)
    cart_page.start_checkout()

    checkout_page = CheckoutPage(page)
    checkout_page.fill_info("Lina", "Liam", "90")
    checkout_page.finish_order()

    expect(checkout_page.checkout_complete_container).to_be_visible()
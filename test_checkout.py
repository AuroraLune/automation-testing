from playwright.sync_api import Page, expect
from inventory_page import InventoryPage
from cart_page import CartPage
from checkout_page import CheckoutPage
import pytest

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

@pytest.mark.parametrize("first, last, postal, expected_error", [
    ("", "Liam", "90", "First Name is required"),
    ("Lina", "", "90", "Last Name is required"),
    ("Lina", "Liam", "", "Postal Code is required")
])

def test_checkout_that_bai(page:Page, da_dang_nhap, first, last, postal, expected_error):
    inventory_page = InventoryPage(page)

    inventory_page.add_backpack_to_cart()
    inventory_page.open_cart()

    cart_page = CartPage(page)

    cart_page.start_checkout()

    checkout_page = CheckoutPage(page)

    checkout_page.fill_info(first, last, postal)

    expect(checkout_page.error).to_contain_text(expected_error)

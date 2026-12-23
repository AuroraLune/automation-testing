from inventory_page import InventoryPage
from cart_page import CartPage
from playwright.sync_api import Page, expect

def test_them_vao_gio(page: Page, da_dang_nhap):
    cart_page = CartPage(page)
    inventory_page = InventoryPage(page)
    inventory_page.add_backpack_to_cart()
    inventory_page.add_tshirt_to_cart()
    inventory_page.open_cart()

    #expect(page.locator(".cart_item")).to_have_count(2)
    expect(cart_page.items).to_have_count(2)
    expect(page.get_by_text("Sauce Labs Backpack", exact=True)).to_be_visible()
    expect(page.get_by_text("Sauce Labs Bolt T-Shirt", exact=True)).to_be_visible()
           

def test_xoa_khoi_gio(page: Page, da_dang_nhap):
    cart_page = CartPage(page)
    inventory_page = InventoryPage(page)
    inventory_page.add_backpack_to_cart()
    inventory_page.open_cart()

    expect(cart_page.items).to_have_count(1)

    backpack = page.get_by_text("Sauce Labs Backpack", exact=True) 
    expect(backpack).to_be_visible() # xác nhận backpack có trong giỏ

    cart_page.remove_backpack_from_cart()

    expect(cart_page.items).to_have_count(0)
    expect(backpack).to_have_count(0) # xác nhận backpack đã xoá khỏi giỏ
    
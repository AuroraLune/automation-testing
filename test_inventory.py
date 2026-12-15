from playwright.sync_api import Page
from inventory_page import InventoryPage

def test_sap_xep_gia_tang_dan(page: Page, da_dang_nhap):
    inventory_page = InventoryPage(page)

    inventory_page.sort_by("lohi")
    lohi_prices = inventory_page.get_prices()

    assert len(lohi_prices) > 0
    assert lohi_prices == sorted(lohi_prices)

def test_sap_xep_gia_giam_dan(page: Page, da_dang_nhap):
    inventory_page = InventoryPage(page)

    inventory_page.sort_by("hilo")
    hilo_prices = inventory_page.get_prices()

    assert len(hilo_prices) > 0
    assert hilo_prices == sorted(hilo_prices, reverse=True)
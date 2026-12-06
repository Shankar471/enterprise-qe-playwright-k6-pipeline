import pytest
from playwright.sync_api import Page
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_user_login_and_add_to_cart(page: Page):
    inventory = InventoryPage(page)
    inventory.navigate()
    inventory.login("standard_user", "secret_sauce")
    inventory.add_first_item_to_cart()
    inventory.verify_cart_count("1")

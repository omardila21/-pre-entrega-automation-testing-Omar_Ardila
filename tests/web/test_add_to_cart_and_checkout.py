from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_add_to_cart_and_checkout(driver, base_url):
    lp = LoginPage(driver)
    lp.visit(base_url)
    lp.login('standard_user', 'secret_sauce')

    ip = InventoryPage(driver)
    ip.add_first_product_to_cart()
    ip.open_cart()

    cp = CartPage(driver)
    assert cp.get_items_count() >= 1
    cp.checkout()

    ch = CheckoutPage(driver)
    ch.fill_info('Omar', 'Ardila', '1000')
    ch.continue_checkout()
    ch.finish()

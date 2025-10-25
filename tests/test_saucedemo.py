import pytest
import time
from selenium import webdriver
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.fixture
def driver():
#Inicializa el navegador (puedes cambiar a Firefox, Edge, etc.)
   driver = webdriver.Chrome()
   driver.maximize_window()
   yield driver
   driver.quit()
    
def test_login_and_navigation(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)


    #Abrir página y login
    login.open()
    time.sleep(5) 
    login.login("standard_user", "secret_sauce")
    login.wait_for_inventory_page()
    time.sleep(2) 

    #  Validar URL correcta
    assert "/inventory.html" in driver.current_url

    # Verificar título
    assert inventory.get_title_text() == "Products"

    # Verificar productos visibles
    assert inventory.is_product_visible()

    # Validar elementos UI (menú, filtro)
    assert inventory.ui_elements_present()
    time.sleep(6) 

def test_add_to_cart(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)
    

    # Login previo
    login.open()
    login.login("standard_user", "secret_sauce")
    login.wait_for_inventory_page()

    # Agregar primer producto
    inventory.add_first_product_to_cart()

    # Verificar contador
    assert inventory.get_cart_count() == 1

    # Navegar al carrito
    inventory.go_to_cart()

    # Verificar producto en carrito
    assert cart.get_cart_items_count() == 1
    time.sleep(5) 

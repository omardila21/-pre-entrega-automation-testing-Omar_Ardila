from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:

    def __init__(self, driver):
        self.driver = driver

    def get_title_text(self):
        return self.driver.find_element(By.CLASS_NAME, "title").text

    def get_title(self):
        return self.get_title_text()

    def add_first_product_to_cart(self):
        self.driver.find_element(By.CLASS_NAME, "btn_inventory").click()

    def get_cart_count(self):
        badge = self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
        return int(badge.text)

    def open_cart(self):
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    def is_product_visible(self):
        products = self.driver.find_elements(By.CLASS_NAME, "inventory_item")
        return len(products) > 0
    
    def go_to_cart(self):
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    def ui_elements_present(self):
        menu = self.driver.find_elements(By.ID, "react-burger-menu-btn")
        filter_dropdown = self.driver.find_elements(By.CLASS_NAME, "product_sort_container")
        return len(menu) > 0 and len(filter_dropdown) > 0

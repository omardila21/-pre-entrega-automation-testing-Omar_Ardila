from selenium.webdriver.common.by import By

class CartPage:

    def __init__(self, driver):
        self.driver = driver

    def get_items_count(self):
        items = self.driver.find_elements(By.CLASS_NAME, "cart_item")
        return len(items)

    def checkout(self):
        self.driver.find_element(By.ID, "checkout").click()

    def get_cart_items_count(self):
        return self.get_items_count()

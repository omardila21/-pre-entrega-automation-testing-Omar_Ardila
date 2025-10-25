from selenium.webdriver.common.by import By

class InventoryPage:
    TITLE = (By.CLASS_NAME, "title")
    PRODUCT_ITEM = (By.CLASS_NAME, "inventory_item")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    FILTER_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    ADD_TO_CART_BUTTON = (By.XPATH, "(//button[contains(@id,'add-to-cart')])[1]")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver

    def get_title_text(self):
        return self.driver.find_element(*self.TITLE).text

    def is_product_visible(self):
        return len(self.driver.find_elements(*self.PRODUCT_ITEM)) > 0

    def ui_elements_present(self):
        menu = self.driver.find_element(*self.MENU_BUTTON)
        filter_ = self.driver.find_element(*self.FILTER_DROPDOWN)
        return menu.is_displayed() and filter_.is_displayed()

    def add_first_product_to_cart(self):
        self.driver.find_element(*self.ADD_TO_CART_BUTTON).click()

    def get_cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def go_to_cart(self):
        self.driver.find_element(*self.CART_LINK).click()

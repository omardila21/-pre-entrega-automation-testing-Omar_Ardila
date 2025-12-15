from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CheckoutPage(BasePage):

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")

    def fill_info(self, first, last, zip_code):
        self.find(*self.FIRST_NAME).send_keys(first)
        self.find(*self.LAST_NAME).send_keys(last)
        self.find(*self.POSTAL_CODE).send_keys(zip_code)
        self.find(*self.CONTINUE).click()   # 🔑 CLAVE

    def continue_checkout(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.CONTINUE)
        ).click()    

    def finish(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.FINISH)
        ).click()
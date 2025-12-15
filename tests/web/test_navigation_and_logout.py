from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_navigation_and_logout(driver, base_url):
    lp = LoginPage(driver)
    lp.visit(base_url)
    lp.login('standard_user', 'secret_sauce')
    ip = InventoryPage(driver)
    menu = driver.find_element(By.ID, 'react-burger-menu-btn')
    menu.click()
    logout = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, 'logout_sidebar_link')))
    logout.click()
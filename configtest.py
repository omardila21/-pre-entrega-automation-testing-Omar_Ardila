import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    # Inicializa el navegador (puedes cambiar a Firefox, Edge, etc.)
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.data_loader import load_users_from_csv

@pytest.mark.web
@pytest.mark.parametrize('user', load_users_from_csv('data/users.csv'))
def test_login_parametrized(driver, base_url, user):
    lp = LoginPage(driver)
    lp.visit(base_url)
    lp.login(user['username'], user['password'])
    if user['username'] == 'standard_user':
        ip = InventoryPage(driver)
        assert 'PRODUCTS' in ip.get_title().upper()
    else:
        assert lp.get_error() != ''

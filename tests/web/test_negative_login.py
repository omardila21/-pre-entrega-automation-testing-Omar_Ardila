from pages.login_page import LoginPage

def test_negative_login(driver, base_url):
    lp = LoginPage(driver)
    lp.visit(base_url)
    lp.login('invalid_user', 'invalid_pass')
    err = lp.get_error()
    assert err != ''

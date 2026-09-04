from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators


class TestLoginUser:

    def test_login_user(self, login_user):
        avatar = WebDriverWait(login_user,10).until(expected_conditions.visibility_of_element_located((Locators.EXCEPTION_CIRCLESMALL)))
        assert avatar.is_displayed()
        username = WebDriverWait(login_user,10).until(expected_conditions.visibility_of_element_located((Locators.EXCEPTION_PROFILETEXT_NAME)))
        assert username.text == 'User.'
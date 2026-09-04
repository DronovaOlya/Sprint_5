from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators


class TestLogoutUser:

    def test_logout_user(self, login_user):
        WebDriverWait(login_user,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_LOGOUT)))
        login_user.find_element(*Locators.BUTTON_LOGOUT).click()

        WebDriverWait(login_user,10).until(expected_conditions.invisibility_of_element_located((Locators.EXCEPTION_CIRCLESMALL)))
        WebDriverWait(login_user,10).until(expected_conditions.invisibility_of_element_located((Locators.EXCEPTION_PROFILETEXT_NAME)))
        button = WebDriverWait(login_user,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_LOGIN_REGISTRATION)))
        assert button.text == 'Вход и регистрация'



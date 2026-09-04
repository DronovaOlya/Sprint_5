from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import pytest
from locators import Locators 
from helpers import random_email, registration_user
from data import INCORRECT_EMAIL

class TestUserRegistration:

    def test_user_registration(self, go_to_site):
        email = random_email()
        WebDriverWait(go_to_site,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_LOGIN_REGISTRATION)))
        go_to_site.find_element(*Locators.BUTTON_LOGIN_REGISTRATION).click()

        WebDriverWait(go_to_site,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_NO_ACCOUNT)))
        go_to_site.find_element(*Locators.BUTTON_NO_ACCOUNT).click()

        WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.INPUT_EMAIL)))
        go_to_site.find_element(*Locators.INPUT_EMAIL).send_keys(email)

        WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.INPUT_PASSWORD)))
        go_to_site.find_element(*Locators.INPUT_PASSWORD).send_keys("123456")

        WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.INPUT_SUBMITPASSWORD)))
        go_to_site.find_element(*Locators.INPUT_SUBMITPASSWORD).send_keys("123456")

        WebDriverWait(go_to_site,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_CREATE_ACCOUNT)))
        go_to_site.find_element(*Locators.BUTTON_CREATE_ACCOUNT).click()

        avatar = WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.EXCEPTION_CIRCLESMALL)))
        assert avatar.is_displayed()
        username = WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.EXCEPTION_PROFILETEXT_NAME)))
        assert username.text == 'User.'

    @pytest.mark.parametrize("incorrect_email", INCORRECT_EMAIL)
    def test_registration_incorrect_email(self, go_to_site, incorrect_email):
        WebDriverWait(go_to_site,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_LOGIN_REGISTRATION)))
        go_to_site.find_element(*Locators.BUTTON_LOGIN_REGISTRATION).click()

        WebDriverWait(go_to_site,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_NO_ACCOUNT)))
        go_to_site.find_element(*Locators.BUTTON_NO_ACCOUNT).click()

        WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.INPUT_EMAIL)))
        go_to_site.find_element(*Locators.INPUT_EMAIL).send_keys(incorrect_email)

        WebDriverWait(go_to_site,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_CREATE_ACCOUNT)))
        go_to_site.find_element(*Locators.BUTTON_CREATE_ACCOUNT).click()

        error = WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.ERROR_EMAIL)))
        assert error.text == 'Ошибка'

        red_border_email = WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.BORDER_EMAIL)))
        border_email = red_border_email.value_of_css_property("border-color")
        assert "rgb(255, 105, 114)" in border_email

        red_border_password = WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.BORDER_PASSWORD)))
        border_password= red_border_password.value_of_css_property("border-color")
        assert "rgb(255, 105, 114)" in border_password

        red_border_submitpassword = WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.BORDER_SUBMITPASSWORD)))
        border_submitpassword = red_border_submitpassword.value_of_css_property("border-color")  
        assert "rgb(255, 105, 114)" in border_submitpassword


    def test_user_exists_registration(self, go_to_site):
        email,password = registration_user(go_to_site)

        WebDriverWait(go_to_site,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_LOGOUT)))
        go_to_site.find_element(*Locators.BUTTON_LOGOUT).click()

        WebDriverWait(go_to_site,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_LOGIN_REGISTRATION)))
        go_to_site.find_element(*Locators.BUTTON_LOGIN_REGISTRATION).click()

        WebDriverWait(go_to_site,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_NO_ACCOUNT)))
        go_to_site.find_element(*Locators.BUTTON_NO_ACCOUNT).click()

        WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.INPUT_EMAIL)))
        go_to_site.find_element(*Locators.INPUT_EMAIL).send_keys(email)

        WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.INPUT_PASSWORD)))
        go_to_site.find_element(*Locators.INPUT_PASSWORD).send_keys(password)

        WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.INPUT_SUBMITPASSWORD)))
        go_to_site.find_element(*Locators.INPUT_SUBMITPASSWORD).send_keys(password)

        WebDriverWait(go_to_site,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_CREATE_ACCOUNT)))
        go_to_site.find_element(*Locators.BUTTON_CREATE_ACCOUNT).click()

        error = WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.ERROR_EMAIL)))
        assert error.text == 'Ошибка'
        
        red_border_email = WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.BORDER_EMAIL)))
        border_email = red_border_email.value_of_css_property("border-color")
        assert "rgb(255, 105, 114)" in border_email
        
        red_border_password = WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.BORDER_PASSWORD)))
        border_password= red_border_password.value_of_css_property("border-color")
        assert "rgb(255, 105, 114)" in border_password
        
        red_border_submitpassword = WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.BORDER_SUBMITPASSWORD)))
        border_submitpassword = red_border_submitpassword.value_of_css_property("border-color")  
        assert "rgb(255, 105, 114)" in border_submitpassword
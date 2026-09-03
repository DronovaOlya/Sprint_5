import random as r
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators


def random_email():
    random_number = r.randint(000, 999)
    return f"test_{random_number}@example.com"


def registration_user(go_to_site):
    email = random_email()
    password = "123456"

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

    WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.EXCEPTION_PROFILETEXT_NAME)))
    return email,password

def random_name():
    random_name = r.randint(000, 999)
    return f"Тест {random_name}"


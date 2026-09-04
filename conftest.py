import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators
from selenium.webdriver.chrome.options import Options
from data import url

chrome_options = Options()


@pytest.fixture(scope='function')
def driver():
    chrome_options = Options()
    prefs = {
    "profile.password_manager_leak_detection": False
    }
    chrome_options.add_experimental_option("prefs", prefs)
    drv = webdriver.Chrome(options=chrome_options)
    yield drv
    drv.quit()

@pytest.fixture(scope='function')
def go_to_site(driver):
    driver.get(url)
    WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(Locators.BUTTON_LOGIN_REGISTRATION))
    return driver

@pytest.fixture(scope='function')
def login_user(driver):
    driver.get(url)

    WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(Locators.BUTTON_LOGIN_REGISTRATION))
    driver.find_element(*Locators.BUTTON_LOGIN_REGISTRATION).click()

    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Locators.INPUT_EMAIL))
    driver.find_element(*Locators.INPUT_EMAIL).send_keys('test_04.09@example.com') #Каждый день нужен новый, старый стирается

    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(Locators.INPUT_PASSWORD))
    driver.find_element(*Locators.INPUT_PASSWORD).send_keys('123456')

    WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(Locators.BUTTON_LOGIN))
    driver.find_element(*Locators.BUTTON_LOGIN).click()

    WebDriverWait(driver,10).until(expected_conditions.visibility_of_element_located((Locators.EXCEPTION_PROFILETEXT_NAME)))
    return driver



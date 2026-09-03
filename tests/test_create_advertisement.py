from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import Locators 
from data import name_order, product_description, cost



class TestCreateAdvertisement:

    def test_creating_unauthorized_user(self, go_to_site):
        WebDriverWait(go_to_site,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_POST_ADVERTISEMENT)))
        go_to_site.find_element(*Locators.BUTTON_POST_ADVERTISEMENT).click()

        check = WebDriverWait(go_to_site,10).until(expected_conditions.visibility_of_element_located((Locators.CHECK_TEXT)))
        assert check.text == 'Чтобы разместить объявление, авторизуйтесь'

    def test_creating_authorized_user(self, login_user):
        
        WebDriverWait(login_user,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_POST_ADVERTISEMENT)))
        login_user.find_element(*Locators.BUTTON_POST_ADVERTISEMENT).click()

        WebDriverWait(login_user,10).until(expected_conditions.visibility_of_element_located((Locators.INPUT_NAME)))
        login_user.find_element(*Locators.INPUT_NAME).send_keys(name_order)

        WebDriverWait(login_user,10).until(expected_conditions.visibility_of_element_located((Locators.TEXTAREA_DESCRIPTION)))
        login_user.find_element(*Locators.TEXTAREA_DESCRIPTION).send_keys(product_description)

        WebDriverWait(login_user,10).until(expected_conditions.visibility_of_element_located((Locators.INPUT_PRICE)))
        login_user.find_element(*Locators.INPUT_PRICE).send_keys(cost)

        WebDriverWait(login_user,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_CATEGORY)))
        login_user.find_element(*Locators.BUTTON_CATEGORY).click()

        WebDriverWait(login_user,10).until(expected_conditions.element_to_be_clickable((Locators.ELEMENT_CATEGORY)))
        login_user.find_element(*Locators.ELEMENT_CATEGORY).click()

        WebDriverWait(login_user,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_CITY)))
        login_user.find_element(*Locators.BUTTON_CITY).click()
        
        WebDriverWait(login_user,10).until(expected_conditions.element_to_be_clickable((Locators.ELEMENT_CITY)))
        login_user.find_element(*Locators.ELEMENT_CITY).click()

        WebDriverWait(login_user,10).until(expected_conditions.element_to_be_clickable((Locators.RADIOBUTTON_CONDITION)))
        login_user.find_element(*Locators.RADIOBUTTON_CONDITION).click()

        WebDriverWait(login_user,10).until(expected_conditions.element_to_be_clickable((Locators.BUTTON_PUBLISH)))
        login_user.find_element(*Locators.BUTTON_PUBLISH).click()

        WebDriverWait(login_user,10).until(expected_conditions.element_to_be_clickable((Locators.SEARCH_BAR)))
        login_user.find_element(*Locators.EXCEPTION_CIRCLESMALL).click()

        WebDriverWait(login_user,10).until(expected_conditions.visibility_of_element_located((Locators.MY_ADS_CARD)))
        my_ads_card = login_user.find_element(*Locators.MY_ADS_CARD).text
        assert my_ads_card == name_order
        








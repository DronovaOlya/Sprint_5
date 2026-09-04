from selenium.webdriver.common.by import By


class Locators:

    BUTTON_LOGIN_REGISTRATION = (By.XPATH, ".//button[@class='buttonSecondary inButtonText undefined inButtonText' and text()='Вход и регистрация']")
    BUTTON_NO_ACCOUNT = (By.XPATH, ".//button[@class='buttonSecondary inButtonText undefined inButtonText' and text()='Нет аккаунта']")
    INPUT_EMAIL = (By.CSS_SELECTOR, "input[name='email']")
    INPUT_PASSWORD = (By.CSS_SELECTOR, "input[name='password']")
    INPUT_SUBMITPASSWORD = (By.CSS_SELECTOR, "input[name='submitPassword']")
    BUTTON_CREATE_ACCOUNT = (By.XPATH, ".//button[@class='buttonPrimary inButtonText undefined inButtonText' and text()='Создать аккаунт']")
    EXCEPTION_CIRCLESMALL = (By.XPATH, ".//button[contains(text(),'Разместить объявление')]/ancestor::div[1]//button[@class='circleSmall']")
    EXCEPTION_PROFILETEXT_NAME = (By.XPATH, ".//button[contains(text(),'Разместить объявление')]/ancestor::div[1]//h3[@class='profileText name']")
    ERROR_EMAIL = (By.XPATH, "//input[@name='email']/ancestor::div[3]/span[@class='input_span__yWPqB']")
    BORDER_EMAIL = (By.XPATH, ".//input[@name='email']/ancestor::div[1]")
    BORDER_PASSWORD = (By.XPATH, ".//input[@name='password']/ancestor::div[1]")
    BORDER_SUBMITPASSWORD = (By.XPATH, ".//input[@name='submitPassword']/ancestor::div[1]")
    BUTTON_LOGIN = (By.XPATH, ".//button[@class='buttonPrimary inButtonText undefined inButtonText' and text()='Войти']")
    BUTTON_LOGOUT = (By.XPATH, ".//button[@class='spanGlobal btnSmall' and text()='Выйти']")
    BUTTON_POST_ADVERTISEMENT = (By.XPATH, ".//button[@type='button' and text()='Разместить объявление']")
    CHECK_TEXT = (By.XPATH, ".//h1[@class='h1' and text()='Чтобы разместить объявление, авторизуйтесь']")
    INPUT_NAME = (By.CSS_SELECTOR, "input[name='name']")
    TEXTAREA_DESCRIPTION = (By.CSS_SELECTOR, "textarea[name='description']")
    INPUT_PRICE = (By.CSS_SELECTOR, "input[name='price']")
    BUTTON_CATEGORY =(By.XPATH, ".//input[@name='category']/following-sibling::button[1][@class='dropDownMenu_arrowDown__pfGL1 dropDownMenu_noDefault__wSKsP']")
    ELEMENT_CATEGORY = (By.XPATH, ".//span[@class='undefined dropDownMenu_textColor__Nyo8k' and text()='Хобби']")
    BUTTON_CITY = (By.XPATH, ".//input[@name='city']/following-sibling::button[1][@class='dropDownMenu_arrowDown__pfGL1 dropDownMenu_noDefault__wSKsP']")
    ELEMENT_CITY = (By.XPATH, ".//span[@class='undefined dropDownMenu_textColor__Nyo8k' and text()='Санкт-Петербург']")
    RADIOBUTTON_CONDITION = (By.XPATH, ".//div[@class='radioUnput_inputRegular__FbVbr']")
    BUTTON_PUBLISH = (By.XPATH, ".//button[@class='buttonPrimary inButtonText undefined inButtonText' and text()='Опубликовать']")
    MY_ADS_CARD = (By.XPATH, ".//div[@class='description']/div[@class='about']/h2[@class='h2']")
    SEARCH_BAR = (By.XPATH, ".//div[@class='input_inputDefaultSearch__EKhe3']")
    




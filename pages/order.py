from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.select import Select
import allure

class OrderScooter:
    BUTTON_ORDER_FIRST = [By.XPATH, ".//div[@class='Header_Nav__AGCXC']/button[text()='Заказать']"]
    BUTTON_ORDER_SECOND = [By.XPATH, "//div[@class='Home_FinishButton__1_cWm']/button[text()='Заказать']"]
    LAST_STEP = [By.XPATH, ".//div[contains(text(), 'Курьер забирает самокат')]"]
    FIELD_FIRST_NAME = [By.XPATH, ".//input[@placeholder='* Имя']"]
    FIELD_LAST_NAME = [By.XPATH, ".//input[@placeholder='* Фамилия']"]
    FIELD_ADDRESS = [By.XPATH, ".//input[@placeholder='* Адрес: куда привезти заказ']"]
    FIELD_METRO = [By.XPATH, ".//input[@placeholder='* Станция метро']"]
    SELECT_METRO_KOMSOMOLSKAYA = [By.XPATH, f".//div[@class='select-search__select']//*[contains(.,'Комсомольская')]"]
    SELECT_METRO_SOKOLNIKI = [By.XPATH, f".//div[@class='select-search__select']//*[contains(.,'Сокольники')]"]
    FIELD_PHONE = [By.XPATH, ".//input[@placeholder='* Телефон: на него позвонит курьер']"]
    BUTTON_NEXT = [By.XPATH, ".//button[text()='Далее']"]
    MODAL_ABOUT_RENT = [By.XPATH, ".//div[text()='Про аренду']"]
    FIELD_WHEN_BRING = [By.XPATH, ".//input[@placeholder='* Когда привезти самокат']"]
    DROPDOWN_RENTAL_PERIOD = [By.CLASS_NAME, 'Dropdown-arrow']
    SELECT_PERIOD_TWO_DAYS = [By.XPATH, ".//div[@class='Dropdown-menu']/div[contains(text(), 'двое суток')]"]
    SELECT_PERIOD_FOUR_DAYS = [By.XPATH, ".//div[@class='Dropdown-menu']/div[contains(text(), 'четверо суток')]"]
    CHECKBOX_COLOR_GREY = [By.XPATH, ".//label[contains(@for, 'grey')]"]
    CHECKBOX_COLOR_BLACK = [By.XPATH, ".//label[contains(@for, 'black')]"]
    FIELD_COMMENT = [By.XPATH, ".//input[@placeholder='Комментарий для курьера']"]
    BUTTON_ORDER_AFTER_FILLING = [By.XPATH, ".//div[@class='Order_Buttons__1xGrp']/button[text()='Заказать']"]
    CONFIRM_MODAL = [By.XPATH, "//div[text()='Хотите оформить заказ?']"]
    BUTTON_YES = [By.XPATH, "//button[contains(text(), 'Да')]"]
    RESULT_MODAL = [By.XPATH, "//div[contains(text(), 'Заказ оформлен')]"]
    BUTTON_LOOK_STATUS = [By.XPATH, "//button[text()='Посмотреть статус']"]
    LOGO_SCOOTER = [By.XPATH, ".//a[@class='Header_LogoScooter__3lsAR']"]
    LOGO_YANDEX = [By.XPATH, ".//a[@class='Header_LogoYandex__3TSOI']"]

    def __init__(self, driver):
        self.driver = driver

    def input_field(self, field, value):
        self.driver.find_element(*field).send_keys(value)

    @allure.step('Заполняем форму "Для кого самокат"')
    def fill_form_who_scooter_for(self, first_name, last_name, address, name_metro, select_metro_button, phone):
        self.input_field(self.FIELD_FIRST_NAME, first_name)
        self.input_field(self.FIELD_LAST_NAME, last_name)
        self.input_field(self.FIELD_ADDRESS, address)
        self.input_field(self.FIELD_METRO, name_metro)
        find_button = WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((select_metro_button)))
        find_button.click()
        self.input_field(self.FIELD_PHONE, phone)       

    @allure.step('Заполняем форму "Про аренду"')
    def fill_form_about_rent(self, when, button_period, button_color, comment):
        self.input_field(self.FIELD_WHEN_BRING, when)
        self.driver.find_element(*self.DROPDOWN_RENTAL_PERIOD).click()
        self.driver.find_element(*button_period).click()
        self.driver.find_element(*button_color).click()
        self.input_field(self.FIELD_COMMENT, comment)
        
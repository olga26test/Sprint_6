from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.select import Select
from locators.order_locators import OrderLocators
import allure


class OrderScooter:
    
    def __init__(self, driver):
        self.driver = driver

    def input_field(self, field, value):
        self.driver.find_element(*field).send_keys(value)

    @allure.step('Заполняем форму "Для кого самокат"')
    def fill_form_who_scooter_for(self, first_name, last_name, address, name_metro, select_metro_button, phone):
        self.input_field(OrderLocators.FIELD_FIRST_NAME, first_name)
        self.input_field(OrderLocators.FIELD_LAST_NAME, last_name)
        self.input_field(OrderLocators.FIELD_ADDRESS, address)
        self.input_field(OrderLocators.FIELD_METRO, name_metro)
        find_button = WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((select_metro_button)))
        find_button.click()
        self.input_field(OrderLocators.FIELD_PHONE, phone)       

    @allure.step('Заполняем форму "Про аренду"')
    def fill_form_about_rent(self, when, button_period, button_color, comment):
        self.input_field(OrderLocators.FIELD_WHEN_BRING, when)
        self.driver.find_element(*OrderLocators.DROPDOWN_RENTAL_PERIOD).click()
        self.driver.find_element(*button_period).click()
        self.driver.find_element(*button_color).click()
        self.input_field(OrderLocators.FIELD_COMMENT, comment)
        
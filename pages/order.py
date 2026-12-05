from locators.order_locators import OrderLocators
from locators.base_page_locators import BasePageLocators
from pages.base_page import BasePage
import allure


class OrderScooter(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)

    def open_main_page(self):
        self.open_page(BasePageLocators.url_main_page)

    def open_order_page(self):
        self.open_page(BasePageLocators.url_order_page)

    def input_field(self, field, value):
        self.find_elm(field).send_keys(value)

    @allure.step('Кликнуть на верхнюю кнопку "Заказать"')
    def click_button_order_first(self):
        self.click(OrderLocators.BUTTON_ORDER_FIRST)

    @allure.step('Кликнуть на нижнюю кнопку "Заказать"')
    def click_button_order_second(self):
        self.click(OrderLocators.BUTTON_ORDER_SECOND)

    @allure.step('Кликнуть на кнопку "Далее"')
    def click_button_next(self):
        self.click(OrderLocators.BUTTON_NEXT)

    @allure.step('Кликнуть на кнопку "Заказать" после заполнения формы')
    def click_button_order_after_filling(self):
        self.click(OrderLocators.BUTTON_ORDER_AFTER_FILLING)

    @allure.step('Кликнуть на кнопку "Да"')
    def click_button_yes(self):
        self.click(OrderLocators.BUTTON_YES)

    @allure.step('Кликнуть на лого "Самокат"')
    def click_button_logo_scooter(self):
        self.click(OrderLocators.LOGO_SCOOTER)

    @allure.step('Кликнуть на лого "Яндекс"')
    def click_button_logo_yandex(self):
        self.click(OrderLocators.LOGO_YANDEX)

    def wait_url_yandex(self):
        self.wait_url(BasePageLocators.url_yandex)

    def wait_confirm_modal(self):
        return self.wait_for_visibility_element(OrderLocators.CONFIRM_MODAL)

    def wait_result_modal(self):
        return self.wait_for_visibility_element(OrderLocators.RESULT_MODAL)

    def wait_modal_about_rent(self):
        return self.wait_for_visibility_element(OrderLocators.MODAL_ABOUT_RENT)

    @allure.step('Заполнить форму "Для кого самокат"')
    def fill_form_who_scooter_for_order_1(self, first_name, last_name, address, name_metro, phone):
        self.input_field(OrderLocators.FIELD_FIRST_NAME, first_name)
        self.input_field(OrderLocators.FIELD_LAST_NAME, last_name)
        self.input_field(OrderLocators.FIELD_ADDRESS, address)
        self.input_field(OrderLocators.FIELD_METRO, name_metro)
        self.click(OrderLocators.SELECT_METRO_SOKOLNIKI)
        self.input_field(OrderLocators.FIELD_PHONE, phone)  


    @allure.step('Заполнить форму "Для кого самокат"')
    def fill_form_who_scooter_for_order_2(self, first_name, last_name, address, name_metro, phone):
        self.input_field(OrderLocators.FIELD_FIRST_NAME, first_name)
        self.input_field(OrderLocators.FIELD_LAST_NAME, last_name)
        self.input_field(OrderLocators.FIELD_ADDRESS, address)
        self.input_field(OrderLocators.FIELD_METRO, name_metro)
        self.click(OrderLocators.SELECT_METRO_KOMSOMOLSKAYA)
        self.input_field(OrderLocators.FIELD_PHONE, phone)      

    @allure.step('Заполнить форму "Про аренду"')
    def fill_form_about_rent_order_1(self, when, comment):
        self.input_field(OrderLocators.FIELD_WHEN_BRING, when)
        self.find_elm(OrderLocators.DROPDOWN_RENTAL_PERIOD).click()
        self.find_elm(OrderLocators.SELECT_PERIOD_TWO_DAYS).click()
        self.find_elm(OrderLocators.CHECKBOX_COLOR_GREY).click()
        self.input_field(OrderLocators.FIELD_COMMENT, comment)

    @allure.step('Заполнить форму "Про аренду"')
    def fill_form_about_rent_order_2(self, when, comment):
        self.input_field(OrderLocators.FIELD_WHEN_BRING, when)
        self.find_elm(OrderLocators.DROPDOWN_RENTAL_PERIOD).click()
        self.find_elm(OrderLocators.SELECT_PERIOD_FOUR_DAYS).click()
        self.find_elm(OrderLocators.CHECKBOX_COLOR_BLACK).click()
        self.input_field(OrderLocators.FIELD_COMMENT, comment)

    @allure.step('Проскроллить до нижней кнопки "Заказать"')
    def scroll_to_bottom_button_order(self):
        self.scroll_to_element(OrderLocators.LAST_STEP)

    @allure.step('Проверить наличие сообщения "Заказ оформлен"')
    def check_order_created(self):
        assert self.wait_result_modal().is_displayed()

    @allure.step('Проверить, что текущий URL соответствует главной странице сайта')
    def check_url_main(self):
        self.check_url(BasePageLocators.url_main_page) 

    @allure.step('Проверить, что текущий URL соответствует главной странице Яндекс')
    def check_url_yandex(self):
        self.check_url(BasePageLocators.url_yandex)


from selenium import webdriver
from pages.order import OrderScooter
from locators.order_locators import OrderLocators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
import allure


class TestOrderScooter:

    driver = None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()

    @allure.title('Проверка процесса заказа от верхней кнопки «Заказать»')
    @allure.description('Проходим весь сценарий заказа от верхней кнопки и проверяем, что есть сообщение "Заказ оформлен"')
    def test_order_by_top_button_success_result(self):
        self.driver.get('https://qa-scooter.education-services.ru/')
        order_scooter = OrderScooter(self.driver)
        self.driver.find_element(*OrderLocators.BUTTON_ORDER_FIRST).click()

        # заполняем форму "Для кого самокат"
        first_name = "Иван"
        last_name = "Иванов"
        address = "г.Екатеринбург, ул.Ленина, д.5"
        name_metro =  'Сокольники'
        select_metro_button = OrderLocators.SELECT_METRO_SOKOLNIKI
        phone = "81111111111"
        order_scooter.fill_form_who_scooter_for(first_name, last_name, address, name_metro, select_metro_button, phone)
        self.driver.find_element(*OrderLocators.BUTTON_NEXT).click()

        # заполняем форму "Про аренду"
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((OrderLocators.MODAL_ABOUT_RENT)))
        when = '30.11.2026'
        button_period = OrderLocators.SELECT_PERIOD_TWO_DAYS
        button_color = OrderLocators.CHECKBOX_COLOR_GREY
        comment = 'Позвоните мне'
        order_scooter.fill_form_about_rent(when, button_period, button_color, comment)
        self.driver.find_element(*OrderLocators.BUTTON_ORDER_AFTER_FILLING).click()

        # подтверждаем заказ
        WebDriverWait(self.driver, 13).until(EC.visibility_of_element_located((OrderLocators.CONFIRM_MODAL)))
        btn_yes = WebDriverWait(self.driver, 3).until(EC.element_to_be_clickable((OrderLocators.BUTTON_YES)))
        btn_yes.click()
        
        # проверяем наличие сообщения "Заказ оформлен"
        created_order = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((OrderLocators.RESULT_MODAL)))
        assert created_order.is_displayed()
        WebDriverWait(self.driver, 3).until(EC.element_to_be_clickable((OrderLocators.BUTTON_LOOK_STATUS)))
        self.driver.find_element(*OrderLocators.BUTTON_LOOK_STATUS).click()

        # проверяем, что по клику на лого Самокат переходим на главную страницу сайта
        self.driver.find_element(*OrderLocators.LOGO_SCOOTER).click()
        assert self.driver.current_url == "https://qa-scooter.education-services.ru/"

        # проверяем, что по клику на лого Яндекс происходит редирект на главную страницу Яндекса
        self.driver.find_element(*OrderLocators.LOGO_YANDEX).click()
        windows = self.driver.window_handles 
        self.driver.switch_to.window(windows[-1])
        WebDriverWait(self.driver, 10).until(EC.url_to_be("https://ya.ru/"))
        assert self.driver.current_url == "https://ya.ru/"

    @allure.title('Проверка процесса заказа от нижней кнопки «Заказать»')
    @allure.description('Проходим весь сценарий заказа от нижней кнопки и проверяем, что есть сообщение "Заказ оформлен"')
    def test_order_by_bottom_button_success_result(self):
        self.driver.get('https://qa-scooter.education-services.ru/')
        order_scooter = OrderScooter(self.driver)

        # скроллим до нижней кнопки "Заказать"
        elm = WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located((OrderLocators.LAST_STEP))) 
        # выбрала элемент, который находится над кнопкой "Заказать", т.к. когда пробовала скроллить до самой кнопки, ее затемняло верхнее меню
        self.driver.execute_script("arguments[0].scrollIntoView();", elm)
        self.driver.find_element(*OrderLocators.BUTTON_ORDER_SECOND).click()

        # заполняем форму "Для кого самокат"
        first_name = "Елена"
        last_name = "Черных"
        address = "г.Москва"
        name_metro =  'Комсомольская'
        select_metro_button = OrderLocators.SELECT_METRO_KOMSOMOLSKAYA
        phone = "79221238565"
        order_scooter.fill_form_who_scooter_for(first_name, last_name, address, name_metro, select_metro_button, phone)
        self.driver.find_element(*OrderLocators.BUTTON_NEXT).click()

        # заполняем форму "Про аренду"
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((OrderLocators.MODAL_ABOUT_RENT)))
        when = '15.12.2026'
        button_period = OrderLocators.SELECT_PERIOD_FOUR_DAYS
        button_color = OrderLocators.CHECKBOX_COLOR_BLACK
        comment = 'Без комментария'
        order_scooter.fill_form_about_rent(when, button_period, button_color, comment)
        self.driver.find_element(*OrderLocators.BUTTON_ORDER_AFTER_FILLING).click()

        # подтверждаем заказ
        WebDriverWait(self.driver, 13).until(EC.visibility_of_element_located((OrderLocators.CONFIRM_MODAL)))
        btn_yes = WebDriverWait(self.driver, 3).until(EC.element_to_be_clickable((OrderLocators.BUTTON_YES)))
        btn_yes.click()
        
        # проверяем наличие сообщения "Заказ оформлен"
        created_order = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located((OrderLocators.RESULT_MODAL)))
        assert created_order.is_displayed()
        WebDriverWait(self.driver, 3).until(EC.element_to_be_clickable((OrderLocators.BUTTON_LOOK_STATUS)))
        self.driver.find_element(*OrderLocators.BUTTON_LOOK_STATUS).click()

        # проверяем, что по клику на лого Самокат переходим на главную страницу сайта
        self.driver.find_element(*OrderLocators.LOGO_SCOOTER).click()
        assert self.driver.current_url == "https://qa-scooter.education-services.ru/"

        # проверяем, что по клику на лого Яндекс происходит редирект на главную страницу Яндекса
        self.driver.find_element(*OrderLocators.LOGO_YANDEX).click()
        windows = self.driver.window_handles 
        self.driver.switch_to.window(windows[-1])
        WebDriverWait(self.driver, 10).until(EC.url_to_be("https://ya.ru/"))
        assert self.driver.current_url == "https://ya.ru/"

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

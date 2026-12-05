from pages.order import OrderScooter
from tests.data import data_for_order_1, data_rent_1, data_for_order_2, data_rent_2
import allure


class TestOrderScooter:

    @allure.title('Проверка процесса заказа от верхней кнопки «Заказать»')
    @allure.description('Проходим весь сценарий заказа от верхней кнопки и проверяем, что есть сообщение "Заказ оформлен"')
    def test_order_by_top_button_success_result(self, driver):
        order_scooter = OrderScooter(driver)
        order_scooter.open_main_page()
        order_scooter.click_button_order_first()
        # заполняем форму "Для кого самокат"
        order_scooter.fill_form_who_scooter_for_order_1(*data_for_order_1)
        order_scooter.click_button_next()
        # заполняем форму "Про аренду"
        order_scooter.wait_modal_about_rent()
        order_scooter.fill_form_about_rent_order_1(*data_rent_1)
        order_scooter.click_button_order_after_filling()
        # подтверждаем заказ
        order_scooter.wait_confirm_modal()
        order_scooter.click_button_yes()   
        # проверяем наличие сообщения "Заказ оформлен"
        order_scooter.check_order_created()

    @allure.title('Проверка лого Самокат')
    @allure.description('Проверяем, что по клику на лого Самокат переходим на главную страницу сайта')
    def test_logo_scooter(self, driver):
        order_scooter = OrderScooter(driver)
        order_scooter.open_order_page()
        order_scooter.click_button_logo_scooter()
        order_scooter.check_url_main()

    @allure.title('Проверка лого Яндекс')
    @allure.description('Проверяем, что по клику на лого Яндекс происходит редирект на главную страницу Яндекса')
    def test_logo_yandex(self, driver):
        order_scooter = OrderScooter(driver)
        order_scooter.open_main_page()
        order_scooter.click_button_logo_yandex()
        order_scooter.switch_to_window()
        order_scooter.wait_url_yandex()
        order_scooter.check_url_yandex()

    @allure.title('Проверка процесса заказа от нижней кнопки «Заказать»')
    @allure.description('Проходим весь сценарий заказа от нижней кнопки и проверяем, что есть сообщение "Заказ оформлен"')
    def test_order_by_bottom_button_success_result(self, driver):
        order_scooter = OrderScooter(driver)
        order_scooter.open_main_page()
        # скроллим до нижней кнопки "Заказать"
        order_scooter.scroll_to_bottom_button_order()
        order_scooter.click_button_order_second()
        # заполняем форму "Для кого самокат"
        order_scooter.fill_form_who_scooter_for_order_2(*data_for_order_2)
        order_scooter.click_button_next()
        # заполняем форму "Про аренду"
        order_scooter.wait_modal_about_rent()
        order_scooter.fill_form_about_rent_order_2(*data_rent_2)
        order_scooter.click_button_order_after_filling()
        # подтверждаем заказ
        order_scooter.wait_confirm_modal()
        order_scooter.click_button_yes()
        # проверяем наличие сообщения "Заказ оформлен"
        order_scooter.check_order_created()

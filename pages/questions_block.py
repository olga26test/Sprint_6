from selenium.webdriver.common.by import By
from locators.questions_block_locators import QuestionsBlockLocators
from locators.base_page_locators import BasePageLocators
from pages.base_page import BasePage
from tests.data import ANSWER_1, question_data
import allure


class QuestionsBlock(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Открыть главную страницу сайта')
    def open_main_page(self):
        self.open_page(BasePageLocators.url_main_page)

    @allure.step('Кликнуть на кнопку соглашения с куками')
    def click_button_cookie(self):
        self.click(QuestionsBlockLocators.BUTTON_COOKIE)

    @allure.step('Проскроллить до блока с вопросами')
    def scroll_to_questions(self):
        self.scroll_to_element(QuestionsBlockLocators.NAME_QUESTIONS_BLOCK)  

    @allure.step('Кликнуть на вопрос')
    def click_question(self, question_index): 
        locator = (By.ID, f"accordion__heading-{question_index}") 
        self.click(locator)

    @allure.step('Получить ответ на свопрос')
    def get_answer(self, answer_index):  
        locator = (By.XPATH, f".//div[@id='accordion__panel-{answer_index}']/p")    
        return self.get_text(locator)



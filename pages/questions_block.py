from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators.questions_block_locators import QuestionsBlockLocators
import allure


class QuestionsBlock:

    def __init__(self, driver):
        self.driver = driver

    # скроллим к блоку с вопросами
    def scroll_to_questions(self):
        elm = WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((QuestionsBlockLocators.NAME_QUESTIONS_BLOCK)))  
        self.driver.execute_script("arguments[0].scrollIntoView();", elm)

    @allure.step('Открываем вопрос')
    def click_question(self, number_question):
        elm = WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((number_question))) 
        elm.click()

    @allure.step('Получаем ответ на вопрос')
    def get_answer(self, number_answer):       
        return self.driver.find_element(*number_answer).text
    
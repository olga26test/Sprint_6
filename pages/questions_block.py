from selenium import webdriver
from selenium.webdriver.common.by import By
# from locators.questions_locators import QuestionsLocators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import allure

class QuestionsBlock:
    BUTTON_COOKIE = [By.XPATH, ".//button[text()='да все привыкли']"]
    NAME_QUESTIONS_BLOCK = [By.XPATH, ".//div[text() ='Вопросы о важном']"]
    QUESTION_1 = [By.ID, "accordion__heading-0"]
    QUESTION_2 = [By.ID, "accordion__heading-1"]
    QUESTION_3 = [By.ID, "accordion__heading-2"]
    QUESTION_4 = [By.ID, "accordion__heading-3"]
    QUESTION_5 = [By.ID, "accordion__heading-4"]
    QUESTION_6 = [By.ID, "accordion__heading-5"]
    QUESTION_7 = [By.ID, "accordion__heading-6"]
    QUESTION_8 = [By.ID, "accordion__heading-7"]
    ANSWER_1 = [By.XPATH, ".//div[@id='accordion__panel-0']/p"]
    ANSWER_2 = [By.XPATH, ".//div[@id='accordion__panel-1']/p"]
    ANSWER_3 = [By.XPATH, ".//div[@id='accordion__panel-2']/p"]
    ANSWER_4 = [By.XPATH, ".//div[@id='accordion__panel-3']/p"]
    ANSWER_5 = [By.XPATH, ".//div[@id='accordion__panel-4']/p"]
    ANSWER_6 = [By.XPATH, ".//div[@id='accordion__panel-5']/p"]
    ANSWER_7 = [By.XPATH, ".//div[@id='accordion__panel-6']/p"]
    ANSWER_8 = [By.XPATH, ".//div[@id='accordion__panel-7']/p"]

    def __init__(self, driver):
        self.driver = driver

    # скроллим к блоку с вопросами
    def scroll_to_questions(self):
        elm = WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((self.NAME_QUESTIONS_BLOCK)))  
        self.driver.execute_script("arguments[0].scrollIntoView();", elm)

    @allure.step('Открываем вопрос')
    def click_question(self, number_question):
        elm = WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located((number_question))) 
        elm.click()

    @allure.step('Получаем ответ на вопрос')
    def get_answer(self, number_answer):       
        return self.driver.find_element(*number_answer).text
    
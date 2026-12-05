from selenium import webdriver
from selenium.webdriver.common.by import By

class QuestionsBlockLocators:
    BUTTON_COOKIE = (By.XPATH, ".//button[text()='да все привыкли']")
    NAME_QUESTIONS_BLOCK = (By.XPATH, ".//div[text() ='Вопросы о важном']")

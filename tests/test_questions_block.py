import pytest
from tests.data import ANSWER_1, question_data
from pages.questions_block import QuestionsBlock
import allure


class TestQiestionsBlock:

    @allure.title('Проверка 1-го вопроса')
    @allure.description('Проверяем, что ответ соответствует вопросу')
    def test_question_1(self, driver): 
        questions_block = QuestionsBlock(driver) 
        questions_block.open_main_page() 
        questions_block.click_button_cookie()
        questions_block.scroll_to_questions()
        questions_block.click_question(0)
        assert questions_block.get_answer(0) == ANSWER_1

    @allure.title('Проверка вопросов, начиная со 2-го')
    @allure.description('Проверяем, что ответ соответствует вопросу')
    @pytest.mark.parametrize('question_index, answer_index, expected_text', question_data)
    def test_question_from_2(self, driver, question_index, answer_index, expected_text): 
        questions_block = QuestionsBlock(driver) 
        questions_block.click_question(question_index)
        assert questions_block.get_answer(answer_index) == expected_text

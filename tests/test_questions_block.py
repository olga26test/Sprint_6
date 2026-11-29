from selenium import webdriver
from pages.questions_block import QuestionsBlock
from locators.questions_block_locators import QuestionsBlockLocators
import allure


class TestQiestionsBlock:

    driver = None

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Firefox()
        cls.driver.get('https://qa-scooter.education-services.ru/')

    @allure.title('Проверка 1-го вопроса')
    @allure.description('Проверяем, что ответ соответствует 1 вопросу')
    def test_question_1(self):
        questions_block = QuestionsBlock(self.driver)
        self.driver.find_element(*QuestionsBlockLocators.BUTTON_COOKIE).click()
        # скроллим до блока с вопросами
        questions_block.scroll_to_questions()
        # открываем 1-ый вопрос
        questions_block.click_question(QuestionsBlockLocators.QUESTION_1)
        # получаем ответ на 1-й вопрос
        received_answer = questions_block.get_answer(QuestionsBlockLocators.ANSWER_1)
        expected_answer = "Сутки — 400 рублей. Оплата курьеру — наличными или картой."
        # проверяем, что ответ соответствует ожидаемому
        assert  received_answer == expected_answer, f'Ожидалось: "{received_answer}", получено: "{expected_answer}"'

    @allure.title('Проверка 2-го вопроса')
    @allure.description('Проверяем, что ответ соответствует 2 вопросу')
    def test_question_2(self):
        questions_block = QuestionsBlock(self.driver)
        questions_block.click_question(QuestionsBlockLocators.QUESTION_2)
        received_answer = questions_block.get_answer(QuestionsBlockLocators.ANSWER_2)
        expected_answer = "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."
        assert  received_answer == expected_answer, f'Ожидалось: "{received_answer}", получено: "{expected_answer}"'

    @allure.title('Проверка 3-го вопроса')
    @allure.description('Проверяем, что ответ соответствует 3 вопросу')
    def test_question_3(self):
        questions_block = QuestionsBlock(self.driver)
        questions_block.click_question(QuestionsBlockLocators.QUESTION_3)
        received_answer = questions_block.get_answer(QuestionsBlockLocators.ANSWER_3)
        expected_answer = "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."
        assert  received_answer == expected_answer, f'Ожидалось: "{received_answer}", получено: "{expected_answer}"'
    
    @allure.title('Проверка 4-го вопроса')
    @allure.description('Проверяем, что ответ соответствует 4 вопросу')
    def test_question_4(self):
        questions_block = QuestionsBlock(self.driver)
        questions_block.click_question(QuestionsBlockLocators.QUESTION_4)
        received_answer = questions_block.get_answer(QuestionsBlockLocators.ANSWER_4)
        expected_answer = "Только начиная с завтрашнего дня. Но скоро станем расторопнее."
        assert  received_answer == expected_answer, f'Ожидалось: "{received_answer}", получено: "{expected_answer}"'

    @allure.title('Проверка 5-го вопроса')
    @allure.description('Проверяем, что ответ соответствует 5 вопросу')
    def test_question_5(self):
        questions_block = QuestionsBlock(self.driver)
        questions_block.click_question(QuestionsBlockLocators.QUESTION_5)
        received_answer = questions_block.get_answer(QuestionsBlockLocators.ANSWER_5)
        expected_answer = "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."
        assert  received_answer == expected_answer, f'Ожидалось: "{received_answer}", получено: "{expected_answer}"'

    @allure.title('Проверка 6-го вопроса')
    @allure.description('Проверяем, что ответ соответствует 6 вопросу')
    def test_question_6(self):
        questions_block = QuestionsBlock(self.driver)
        questions_block.click_question(QuestionsBlockLocators.QUESTION_6)
        received_answer = questions_block.get_answer(QuestionsBlockLocators.ANSWER_6)
        expected_answer = "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."
        assert  received_answer == expected_answer, f'Ожидалось: "{received_answer}", получено: "{expected_answer}"'

    @allure.title('Проверка 7-го вопроса')
    @allure.description('Проверяем, что ответ соответствует 7 вопросу')
    def test_question_7(self):
        questions_block = QuestionsBlock(self.driver)
        questions_block.click_question(QuestionsBlockLocators.QUESTION_7)
        received_answer = questions_block.get_answer(QuestionsBlockLocators.ANSWER_7)
        expected_answer = "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."
        assert  received_answer == expected_answer, f'Ожидалось: "{received_answer}", получено: "{expected_answer}"'

    @allure.title('Проверка 8-го вопроса')
    @allure.description('Проверяем, что ответ соответствует 8 вопросу')
    def test_question_8(self):
        questions_block = QuestionsBlock(self.driver)
        questions_block.click_question(QuestionsBlockLocators.QUESTION_8)
        received_answer = questions_block.get_answer(QuestionsBlockLocators.ANSWER_8)
        expected_answer = "Да, обязательно. Всем самокатов! И Москве, и Московской области."
        assert  received_answer == expected_answer, f'Ожидалось: "{received_answer}", получено: "{expected_answer}"'

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import allure


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def wait_for_visibility_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_to_be_clicable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_url(self, locator):
        return self.wait.until(EC.url_to_be(locator))

    def open_page(self, url):
        self.driver.get(url)

    def switch_to_window(self):
        windows = self.driver.window_handles 
        self.driver.switch_to.window(windows[-1])

    def find_elm(self, locator): 
        return self.driver.find_element(*locator)
        
    def click(self, locator): 
        element = self.wait_to_be_clicable(locator) 
        element.click() 

    def scroll_to_element(self, locator):
        element = self.wait_for_visibility_element(locator) 
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def get_text(self, locator): 
        element = self.wait_for_visibility_element(locator)
        return element.text 

    def check_url(self, url):
        current_url = self.driver.current_url 
        expected_url = url 
        assert current_url == expected_url, f"Ожидался URL: {expected_url}, но получен: {current_url}"




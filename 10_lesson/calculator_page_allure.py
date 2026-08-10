from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure

class CalculatorPage:

    DELAY_INPUT = (By.CSS_SELECTOR, '#delay')
    RESULT = (By.CLASS_NAME, ".screen")


    def __init__(self, driver, url):
        """Конструктор класса CalculatorPage"""
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(self.driver, 50)

    allure.step ("Открытие страницы калькулятора")
    def open_calculator_page(self):
        """Открывает страницу калькулятора"""
        self.driver.get(self.url)
        
    allure.step ("Установка задержки секунд")
    def set_delay(self):
        delay_input = self.wait.until(EC.presence_of_element_located(
            self.DELAY_INPUT
        ))
        delay_input.clear()
        delay_input.send_keys("45")

    allure.step ("Нажатие кнопок buttons")
    def enter_expression(self):
            buttons = ["7", "+", "8", "="]
            for button in buttons:
                xpath = f"//span[text()='{button}']"
                self.driver.find_element(By.XPATH, xpath).click()

    allure.step ("Получение результата с экрана калькулятора")
    def get_result(self):
        """Возвращает текущий результат с экрана калькулятора
        :return: str - текст результат на экране калькулятора"""
        result = self.wait.until(
             EC.text_to_be_present_in_element(self.RESULT, "15")
             )
        return result.text
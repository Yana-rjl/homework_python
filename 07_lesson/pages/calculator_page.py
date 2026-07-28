from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:

    DELAY_INPUT = (By.CSS_SELECTOR, '#delay')
    RESULT = (By.CLASS_NAME, ".screen")



    def __init__(self, driver, url):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(self.driver, 50)

    # 1. Открываем страницу калькулятора:
    def open_calculator_page(self):
        self.driver.get(self.url)
        
    # 2. В поле ввода по локатору #delay вводим значение 45.
    def set_delay(self):
        delay_input = self.wait.until(EC.presence_of_element_located(
            self.DELAY_INPUT
        ))
        delay_input.clear()
        delay_input.send_keys("45")

    # 3. Нажимаем на кнопки: 7 + 8 =
    def enter_expression(self):
            buttons = ["7", "+", "8", "="]
            for button in buttons:
                xpath = f"//span[text()='{button}']"
                self.driver.find_element(By.XPATH, xpath).click()

    # 4. Проверяем (assert), что в окне отобразится
    # результат 15 через 45 секунд.
    def get_result(self):
        result = self.wait.until(
             EC.text_to_be_present_in_element(self.RESULT, "15")
             )
        return result.text
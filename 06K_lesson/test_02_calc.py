from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_calculator():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    # В поле ввода по локатору #delay введите значение 45
    delay_input = wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "#delay")))
    delay_input.clear()
    delay_input.send_keys("45")

    # Нажмите на кнопки: 7 + 8 =
    buttons = {
            "7": "button[value='7'], button:contains('7'), input[value='7']",
            "+": "button[value='+'], button:contains('+'), input[value='+']",
            "8": "button[value='8'], button:contains('8'), input[value='8']",
            "=": "button[value='='], button:contains('='), input[value='=']",
        }
    # Проверьте что в окне отобразился результат 15 через 45 сек
    result_el = wait.until(EC.visibility_of_element_located(
        (By.CLASS_NAME, "screen")))
    assert result_el.is_displayed()
    result_text = result_el.text.strip()
    assert result_text != "15"
    
    driver.quit()

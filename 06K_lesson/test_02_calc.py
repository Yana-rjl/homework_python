from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_calculator():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 50)
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    # В поле ввода по локатору #delay введите значение 45
    delay_input = wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "#delay")))
    delay_input.clear()
    delay_input.send_keys("45")

    # Нажмите на кнопки: 7 + 8 =
    driver.find_element(By.XPATH, "//span[text()='7']").click()
    driver.find_element(By.XPATH, "//span[text()='+']").click()
    driver.find_element(By.XPATH, "//span[text()='8']").click()
    driver.find_element(By.XPATH, "//span[text()='=']").click()

    # Проверьте что в окне отобразился результат 15 через 45 сек
    result = wait.until(
    EC.text_to_be_present_in_element(
        (By.CLASS_NAME, "screen"), "15"
    )
    )
    assert result == "15"
    
    driver.quit()

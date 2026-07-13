from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_dynamic_loading():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")

    # Найдите и нажмите на кнопку Старт
    remove_btn = driver.find_element(By.CSS_SELECTOR, "#start button")
    remove_btn.click()

    # Дождитесь появления текста Hello World!
    message = wait.until(
        EC.text_to_be_present_in_element((By.ID, "finish"), "Hello World!")
    )
    
    # Сделайте скриншот страницы
    driver.save_screenshot("screenshots/full_screen.png")

    # Проверьте, что появившийся текст равен Hello World!
    message_element = driver.find_element(By.ID, "finish")
    assert message_element.text == "Hello World!"

    driver.quit()

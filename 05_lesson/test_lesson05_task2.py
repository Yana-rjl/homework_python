from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

def test_page_submission():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.org/forms/post")
    driver.maximize_window()
    sleep(3)

    driver.find_element(By.NAME, "custname").send_keys("Алексей")

    # Поиск кнопки отправки и клик на нее
    submit_btn = driver.find_element(By.XPATH, "//button[text()='Submit order']")
    submit_btn.click()
    sleep(3)

    # Проверка изменения URL после нажатия
    current_url = driver.current_url
    assert current_url != "https://httpbin.org/forms/post", "URL не изменился после отправки формы"
    print(f"URL успешно изменился: {current_url}")


    driver.quit()

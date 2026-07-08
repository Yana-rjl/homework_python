from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

def test_page_navigation():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.org/")
    driver.maximize_window()
    sleep(3)

    driver.find_element(By.LINK_TEXT, "HTML form").click()
    sleep(3)

    assert "/forms/post" in driver.current_url, "URL не изменился на /form/post"

    driver.back()
    sleep(3)

    assert driver.current_url == "https://httpbin.org/", "Не вернулись на исходный URL"

    driver.quit()


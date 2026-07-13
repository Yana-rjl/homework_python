from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Предусловие: Создано два аккаунта на https://gitflic.ru/

def test_session_storage_auth():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    # Откройте страницу https://gitflic.ru/
    driver.get("https://gitflic.ru/")

    # Установите cookie пользователя 1
    driver.add_cookie({
      "name": "SESSION",
      "value": "MTA3YWY5YjktNjlhOC00NzFlLTgzMTItODczNzNjOTYzZDM1",
      "domain": "gitflic.ru"
   })
    
    # Обновить страницу
    driver.refresh()

    # Перейти на страницу пользователя 1
    driver.get("https://gitflic.ru/user/airsworld")

    # Сохраните текущий URL
    url_user1 = driver.current_url


    # Удаляем все cookies (выходим из аккаунта)
    driver.delete_all_cookies()

    # Установите cookie пользователя 2
    driver.add_cookie({
      "name": "SESSION",
      "value": "OGU2ZWM3YjMtODdmZS00NmFhLWI5ZWItOTBiOWRjZDdlYTAz",
      "domain": "gitflic.ru"
   })
    
      # Обновить страницу
    driver.refresh()

    # Перейти на страницу пользователя 2
    driver.get("https://gitflic.ru/user/ray123")

    # Сохраните текущий URL
    url_user2 = driver.current_url

    # Удаляем все cookies (выходим из аккаунта)
    driver.delete_all_cookies()

    # Проверьте что url1 и url2 различаются
    assert url_user1 != url_user2, "URLs должны отличаться"

    driver.quit()









    


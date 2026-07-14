from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_shop():
    driver = webdriver.Firefox()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)
    driver.get("https://www.saucedemo.com/")

    # Авторизуйтесь как пользователь standard_user
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")

    # Нажать кнопку Login
    driver.find_element(By.ID, "login-button").click()
      
# Добавьте в корзину товары
    wait.until(EC.element_to_be_clickable(
        (By.ID, "add-to-cart-sauce-labs-backpack"))).click()
    wait.until(EC.element_to_be_clickable(
        (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt"))).click()
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    wait.until(EC.element_to_be_clickable(
        (By.ID, "add-to-cart-sauce-labs-onesie"))).click()
 
# Перейдите в корзину
    driver.execute_script("window.scrollTo(0, 0);")
    wait.until(EC.element_to_be_clickable(
        (By.ID, "shopping_cart_container"))).click()

# Нажмите Checkout
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    wait.until(EC.element_to_be_clickable(
        (By.ID, "checkout"))).click()

# Заполните форму
    driver.find_element(By.ID, "first-name").send_keys("Яна")
    driver.find_element(By.ID, "last-name").send_keys("Моисеева")
    driver.find_element(By.ID, "postal-code").send_keys("404106")

# Нажмите кнопку Continue
    driver.find_element(By.ID, "continue").click()  

# Прочитайте на странице итоговую стоимось Total = 58,29$
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);") 
    total = driver.find_element(By.CLASS_NAME, "summary_total_label").text
    assert total == "Total: $58.29"
    
    driver.quit()

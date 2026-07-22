from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ShopPage:

    USER_NAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    CART_BUTTON = (By.ID, "shopping_cart_container")
    CHECKOUT = (By.ID, "checkout")
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    TOTAL = (By.CLASS_NAME, "summary_total_label")


    def __init__(self, driver, url):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(self.driver, 10)

    # 1. Открыть страницу магазина:
    def open_shop_page(self):
        self.driver.get(self.url)

    # Ввести username, пароль, нажать кнопку Login:
    def auth_user(self, username, pas):
        user_name = self.wait.until(EC.presence_of_element_located(
            self.USER_NAME))
        user_name.send_keys("standard_user")
        password = self.wait.until(EC.presence_of_element_located(
            self.PASSWORD))
        password.send_keys("secret_sauce")
        login_button = self.wait.until(EC.presence_of_element_located(
            self.LOGIN_BUTTON)
            )
        login_button.click()

    # 2. Добавить товары в корзину  3. Перейти в корзину:  4.Нажать кнопку chekout
    def add_product(self):
        self.wait.until(EC.element_to_be_clickable(
        (By.ID, "add-to-cart-sauce-labs-backpack"))).click()
        self.wait.until(EC.element_to_be_clickable(
        (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt"))).click()
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        self.wait.until(EC.element_to_be_clickable(
        (By.ID, "add-to-cart-sauce-labs-onesie"))).click()

        self.driver.execute_script("window.scrollTo(0, 0);")
        self.wait.until(EC.element_to_be_clickable(
        (self.CART_BUTTON))).click()

        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        self.wait.until(EC.element_to_be_clickable(
        (self.CHECKOUT))).click()

    # 5. Заполнить форму:
    def complete_form(self, name, surname, code):
        first_name = self.wait.until(EC.presence_of_element_located(
            self.FIRST_NAME))
        first_name.send_keys("Яна")
        last_name = self.wait.until(EC.presence_of_element_located(
            self.LAST_NAME))
        last_name.send_keys("Моисеева")
        code_city = self.wait.until(EC.presence_of_element_located(
            self.POSTAL_CODE))
        code_city.send_keys("404106")
        continue_button = self.wait.until(EC.presence_of_element_located(
            self.CONTINUE)
            )
        continue_button.click()

        # 6. Проверить итоговую стоимость:
    def total_cost(self):
         total = self.driver.find_element(self.TOTAL, "$58.29")
         return total.text
    


            
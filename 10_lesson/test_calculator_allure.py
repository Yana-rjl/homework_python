import pytest
from selenium import webdriver
from calculator_page_allure import CalculatorPage
import allure

@pytest.fixture
def driver():
    """фикстура для инициализации и завершения работы драйвера"""
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.title("Проверка сложения 7 + 8 = 15 на калькуляторе")
@allure.description("Тест проверяет, что калькулятор корректно складывает числа 7 и 8 и возвращает результат 15")
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.BLOCKER)
def test_calculator(driver):
    url = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"

    calc_page = CalculatorPage(driver, url)

    with allure.step("Открыть страницу калькулятора"):     
        calc_page.open_calculator_page()

    with allure.step("Установить задержку в секундах"): 
        calc_page.set_delay()

    with allure.step("Ввести выражение: 7 + 8 ="): 
        calc_page.enter_expression()

    with allure.step("Получить результат с экрана калькулятора"): 
        calc_page.get_result()

    with allure.step("Проверить, что результат равен 15"): 
        assert calc_page.get_result() == "15"
        
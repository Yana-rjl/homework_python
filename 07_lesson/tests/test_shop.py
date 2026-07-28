import pytest
from selenium import webdriver
from pages.shop_page import ShopPage


def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_shop(driver):
    url = "https://www.saucedemo.com/"
    shop_page = ShopPage(driver, url)
    shop_page.open_shop_page()
    shop_page.auth_user()
    shop_page.add_product()
    shop_page.complete_form()
    assert shop_page.get_total() == "$58.29"
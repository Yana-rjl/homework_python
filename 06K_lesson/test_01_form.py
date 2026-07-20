from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_form():
    driver = webdriver.Edge()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/data-types.html")
   
# Заполнить форму значениями
    wait.until(EC.visibility_of_element_located(
        (By.NAME, "first-name"))).send_keys("Иван")
    driver.find_element(By.NAME, "last-name").send_keys("Петров")
    driver.find_element(By.NAME, "address").send_keys("Ленина, 55-3")
    driver.find_element(By.NAME, "e-mail").send_keys("test@skypro.com")
    driver.find_element(By.NAME, "phone").send_keys("+7985899998787")
    driver.find_element(By.NAME, "city").send_keys("Москва")
    driver.find_element(By.NAME, "country").send_keys("Россия")
    driver.find_element(By.NAME, "job-position").send_keys("QA")
    driver.find_element(By.NAME, "company").send_keys("SkyPro")

# Нажать кнопку submit
    btn_submit = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, 
             "button[type='submit'], input[type='submit']"))
    )
    btn_submit.click()

# Проверить, что поле "Zip code" подсвечено красным
    zip_code = driver.find_element(By.ID, "zip-code")
    color_zip = zip_code.value_of_css_property('border-color')
    assert "rgb(245, 194, 199)" in color_zip

# Проверить, что остальные поля подсвечены зеленым
    field_first_name = driver.find_element(By.ID, "first-name")
    color_first_name = field_first_name.value_of_css_property(
        'border-color')
    assert "rgb(186, 219, 204)" in color_first_name

    field_last_name = driver.find_element(By.ID, "last-name")
    color_last_name = field_last_name.value_of_css_property(
        'border-color')
    assert "rgb(186, 219, 204)" in color_last_name

    field_address = driver.find_element(By.ID, "address")
    color_address = field_address.value_of_css_property(
        'border-color')
    assert "rgb(186, 219, 204)" in color_address

    field_email = driver.find_element(By.ID, "e-mail")
    color_email = field_email.value_of_css_property('border-color')
    assert "rgb(186, 219, 204)" in color_email

    field_phone = driver.find_element(By.ID, "phone")
    color_phone = field_phone.value_of_css_property('border-color')
    assert "rgb(186, 219, 204)" in color_phone

    field_city = driver.find_element(By.ID, "city")
    color_city = field_city.value_of_css_property('border-color')
    assert "rgb(186, 219, 204)" in color_city

    field_country = driver.find_element(By.ID, "country")
    color_country = field_country.value_of_css_property('border-color')
    assert "rgb(186, 219, 204)" in color_country

    field_job_position = driver.find_element(By.ID, "job-position")
    color_job_position = field_job_position.value_of_css_property(
        'border-color')
    assert "rgb(186, 219, 204)" in color_job_position

    field_company = driver.find_element(By.ID, "company")
    color_company = field_company.value_of_css_property(
        'border-color')
    assert "rgb(186, 219, 204)" in color_company
    
    driver.quit()

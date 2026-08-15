from selenium import webdriver
from selenium.webdriver.common.by import By

def test_form_submission():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.qa-territory.online/forms/post")

    # Шаг 2: Найдите поле ввода с названием custname
    input_field = driver.find_element(By.NAME, "custname")

    # Шаг 3: Введите в него ваше имя
    input_field.send_keys("Иван")

    # Шаг 4: Найдите кнопку Submit и нажмите на нее
    submit_button = driver.find_element(By.XPATH, "//button[text()='Submit']")
    submit_button.click()

    # Шаг 5: Проверьте, что после нажатия URL изменился
    assert driver.current_url != "https://httpbin.qa-territory.online/forms/post", \
        "URL не изменился после нажатия кнопки Submit"

    driver.quit()

    #коммит для Pull Reguest
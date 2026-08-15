from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_navigation():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    # Шаг 1: Откройте страницу https://httpbin.qa-territory.online
    driver.get("https://httpbin.qa-territory.online")
    original_url = driver.current_url

    # Шаг 2: Найдите и кликните на ссылку HTML Form
    link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "HTML Form")))
    link.click()

    # Шаг 3: Проверьте, что URL изменился на /forms/post
    assert driver.current_url.endswith("/forms/post"), f"Ожидался URL, оканчивающийся на /forms/post, но получен: {driver.current_url}"

    # Шаг 4: Вернитесь назад на главную страницу
    driver.back()

    # Шаг 5: Проверьте, что вернулись на исходный URL
    assert driver.current_url == original_url, f"Ожидался исходный URL: {original_url}, но получен: {driver.current_url}"

    driver.quit()

    #коммит для Pull Reguest
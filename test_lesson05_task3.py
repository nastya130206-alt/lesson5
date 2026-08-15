from selenium import webdriver
from selenium.webdriver.common.by import By

def test_multiple_elements():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.qa-territory.online/links/10")

    # Шаг 2: Найдите все ссылки на странице (тег <a>)
    links = driver.find_elements(By.TAG_NAME, "a")

    # Шаг 3: Проверьте, что количество ссылок равно 9
    assert len(links) == 9, f"Ожидалось 9 ссылок, но найдено: {len(links)}"

    # Шаг 4: Проверьте, что все ссылки отображаются на странице
    for link in links:
        assert link.is_displayed(), "Одна из ссылок не отображается на странице"

    # Шаг 5: Проверьте, что текст первой ссылки содержит "1"
    first_link_text = links.text
    assert "1" in first_link_text, f"Текст первой ссылки не содержит '1', найден: '{first_link_text}'"

    driver.quit()

    #коммит для Pull Reguest
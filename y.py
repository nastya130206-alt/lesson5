from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

options = Options()
options.add_experimental_option("detach", True)  # Браузер не закроется после теста

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()),
                         options=options)

# Ваш код теста
driver.get("https://httpbin.qa-territory.online/forms/post")
# ... остальные действия ...

# driver.quit()  # Эту строку можно закомментировать на время отладки



#коммит для Pull Reguest
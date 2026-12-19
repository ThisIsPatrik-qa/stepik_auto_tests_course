import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

# Выберите нужную ссылку:
link = "https://suninjuly.github.io/selects1.html"
# link = "https://suninjuly.github.io/selects1.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Забираем текст обоих чисел и переводим в int для сложения
    num1 = int(browser.find_element(By.ID, "num1").text)
    num2 = int(browser.find_element(By.ID, "num2").text)
    
    # 2. Считаем сумму и переводим обратно в строку str() (иначе будет ошибка TypeError)
    total = str(num1 + num2)

    # 3. Находим список <select> и выбираем нужный ответ по value
    select = Select(browser.find_element(By.TAG_NAME, "select"))
    select.select_by_value(total)

    # 4. Нажимаем Submit
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    # 5. Выводим проверочный код из всплывающего окна в консоль
    alert = browser.switch_to.alert
    print("КОД ДЛЯ STEPIK:", alert.text.split(": ")[-1].strip())

finally:
    time.sleep(5)
    browser.quit()
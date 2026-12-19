import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

# 1. Открываем страницу http://github.io
link = "http://suninjuly.github.io/alert_accept.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    # 2. Нажимаем на кнопку "I want to go on a magical journey!"
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    # 3. Переключаемся на окно confirm и принимаем его (нажимаем OK)
    confirm = browser.switch_to.alert
    confirm.accept()

    # 4. На новой странице считываем x, считаем ответ и отправляем форму
    x = browser.find_element(By.ID, "input_value").text
    browser.find_element(By.ID, "answer").send_keys(calc(x))
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    # Выводим итоговое проверочное число из финального alert в консоль
    final_alert = browser.switch_to.alert
    print("КОД ДЛЯ ОТВЕТА:", final_alert.text.split(": ")[-1].strip())

finally:
    time.sleep(5)
    browser.quit()

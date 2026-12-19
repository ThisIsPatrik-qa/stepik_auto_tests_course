import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

# 1. Открываем страницу https://github.io
link = "https://SunInJuly.github.io/execute_script.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Считываем x и считаем y
    x = browser.find_element(By.ID, "input_value").text
    y = calc(x)

    # 2. Вводим ответ и отмечаем чекбокс (они вверху и не перекрыты)
    browser.find_element(By.ID, "answer").send_keys(y)
    browser.find_element(By.ID, "robotCheckbox").click()

    # 3. Проскролливаем страницу непосредственно до радиокнопки Robots rule!
    robots_radio = browser.find_element(By.ID, "robotsRule")
    browser.execute_script("return arguments[0].scrollIntoView(true);", robots_radio)
    robots_radio.click()

    # 4. Нажимаем кнопку Submit (она сразу под радиокнопкой и уже в верхней части экрана)
    button = browser.find_element(By.TAG_NAME, "button")
    browser.execute_script("return arguments[0].scrollIntoView(true);", button)
    button.click()

    # 5. Выводим проверочный код в консоль
    alert = browser.switch_to.alert
    print("КОД ДЛЯ ОТВЕТА:", alert.text.split(": ")[-1].strip())

finally:
    time.sleep(5)
    browser.quit()
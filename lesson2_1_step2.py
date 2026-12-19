import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

browser = webdriver.Chrome()
browser.get("http://suninjuly.github.io/get_attribute.html")

try:
    # Находим картинку-сундук и достаём число из атрибута valuex
    treasure = browser.find_element(By.ID, "treasure")
    x = treasure.get_attribute("valuex")

    # Считаем ответ и заполняем форму
    browser.find_element(By.ID, "answer").send_keys(calc(x))
    browser.find_element(By.ID, "robotCheckbox").click()
    browser.find_element(By.ID, "robotsRule").click()
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    # Выводим свежий код в консоль
    alert = browser.switch_to.alert
    print("КОД ДЛЯ ОТВЕТА:", alert.text.split(": ")[-1])

finally:
    time.sleep(5)
    browser.quit()
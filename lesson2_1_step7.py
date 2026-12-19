import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

# 1. Открываем страницу http://github.io
link = "http://suninjuly.github.io/redirect_accept.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    # 2. Нажимаем на кнопку (она откроет новую вкладку в браузере)
    browser.find_element(By.CSS_SELECTOR, "button.trollface").click()

    # 3. Получаем имя второй вкладки (индекс 1) и переключаемся на неё
    new_window = browser.window_handles[1]
    browser.switch_to.window(new_window)

    # 4. В новой вкладке считываем x, считаем ответ и отправляем форму
    x = browser.find_element(By.ID, "input_value").text
    browser.find_element(By.ID, "answer").send_keys(calc(x))
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    # Выводим проверочный код в консоль
    alert = browser.switch_to.alert
    print("КОД ДЛЯ ОТВЕТА:", alert.text.split(": ")[-1].strip())

finally:
    time.sleep(5)
    browser.quit()

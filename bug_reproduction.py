import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

# 1. Открываем страницу
link = "http://suninjuly.github.io/explicit_wait2.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    # 2. Ждём (с запасом до 15 секунд), пока в элементе с id="price" не появится текст "$100"
    WebDriverWait(browser, 15).until(
        EC.text_to_be_present_in_element((By.ID, "price"), "$100")
    )

    # 3. Нажимаем кнопку "Book"
    browser.find_element(By.ID, "book").click()

    # 4. Решаем математическую задачу и отправляем решение
    x = browser.find_element(By.ID, "input_value").text
    browser.find_element(By.ID, "answer").send_keys(calc(x))
    browser.find_element(By.ID, "solve").click()

    # Выводим проверочный код в консоль
    alert = browser.switch_to.alert
    print("КОД ДЛЯ ОТВЕТА:", alert.text.split(": ")[-1].strip())

finally:
    time.sleep(5)
    browser.quit()

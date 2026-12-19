import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. Открываем страницу http://github.io
link = "http://suninjuly.github.io/file_input.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    # 2. Заполняем обязательные текстовые поля: имя, фамилия, email
    browser.find_element(By.NAME, "firstname").send_keys("Ivan")
    browser.find_element(By.NAME, "lastname").send_keys("Petrov")
    browser.find_element(By.NAME, "email").send_keys("test@example.com")

    # 3. Определяем путь к файлу в папке со скриптом и создаём пустой .txt файл
    current_dir = os.path.abspath(os.path.dirname(__file__))
    file_path = os.path.join(current_dir, "file.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        pass

    # Находим поле загрузки файла и передаём ему путь
    browser.find_element(By.ID, "file").send_keys(file_path)

    # 4. Нажимаем кнопку "Submit"
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    # Выводим проверочный код в консоль
    alert = browser.switch_to.alert
    print("КОД ДЛЯ ОТВЕТА:", alert.text.split(": ")[-1].strip())

finally:
    time.sleep(5)
    browser.quit()

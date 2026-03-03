import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

link = "http://suninjuly.github.io/alert_accept.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    # Нажать на кнопку
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

    # Принять confirm
    confirm = browser.switch_to.alert
    confirm.accept()

    # На новой странице решить капчу
    x_element = browser.find_element(By.ID, "input_value")
    x = x_element.text
    y = calc(x)

    input_field = browser.find_element(By.ID, "answer")
    input_field.send_keys(y)

    submit_button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    submit_button.click()

    # Ожидаем появления алерта с результатом
    time.sleep(1)
    alert = browser.switch_to.alert
    alert_text = alert.text
    print(f"Результат: {alert_text}")
    
    # Можно также извлечь само число, если оно нужно отдельно
    # answer = alert_text.split(': ')[-1]
    # print(f"Число: {answer}")

finally:
    time.sleep(10)
    browser.quit()

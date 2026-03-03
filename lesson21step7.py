import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By


def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))


link = "http://suninjuly.github.io/get_attribute.html"

try:
    # Инициализируем браузер
    browser = webdriver.Chrome()
    # Открываем указанную страницу
    browser.get(link)

    # Находим картинку сундука по ее id
    treasure = browser.find_element(By.ID, "treasure")
    
    # Вытаскиваем значение переменной x из атрибута valuex
    x = treasure.get_attribute("valuex")
    
    # Считаем математическую функцию
    y = calc(x)

    # Находим поле для ввода ответа и отправляем туда вычисленное значение
    answer_input = browser.find_element(By.ID, "answer")
    answer_input.send_keys(y)

    # Находим чекбокс "I'm the robot" и кликаем
    robot_checkbox = browser.find_element(By.ID, "robotCheckbox")
    robot_checkbox.click()

    # Находим радиобаттон "Robots rule" и кликаем
    robots_rule_radio = browser.find_element(By.ID, "robotsRule")
    robots_rule_radio.click()

    # Находим кнопку Submit и нажимаем на нее
    submit_button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_button.click()

finally:
    # Даем 10 секунд времени, чтобы успеть скопировать код из alert
    time.sleep(10)
    
    # Закрываем браузер
    browser.quit()

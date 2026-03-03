import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By


def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))


link = "https://suninjuly.github.io/math.html"

try:
    # Инициализируем браузер
    browser = webdriver.Chrome()
    # Открываем указанную страницу
    browser.get(link)

    # Находим элемент, в котором хранится значение x, по его id ("input_value")
    x_element = browser.find_element(By.ID, "input_value")
    
    # Считываем текст из найденного элемента
    x = x_element.text
    
    # Вычисляем значение функции от x с помощью предоставленной функции calc()
    y = calc(x)

    # Находим текстовое поле для ввода ответа по его id ("answer")
    answer_input = browser.find_element(By.ID, "answer")
    
    # Вводим вычисленный ответ в текстовое поле
    answer_input.send_keys(y)

    # Находим checkbox "I'm the robot" по его id ("robotCheckbox") и кликаем по нему
    robot_checkbox = browser.find_element(By.ID, "robotCheckbox")
    robot_checkbox.click()

    # Находим radiobutton "Robots rule!" по его id ("robotsRule") и кликаем по нему
    robots_rule_radio = browser.find_element(By.ID, "robotsRule")
    robots_rule_radio.click()

    # Находим кнопку "Submit" и нажимаем на нее
    submit_button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_button.click()

finally:
    # Даем немного времени, чтобы скрипт не закрыл браузер мгновенно, 
    # и мы могли успеть скопировать код из alert
    time.sleep(10)
    
    # Закрываем браузер после всех манипуляций
    browser.quit()

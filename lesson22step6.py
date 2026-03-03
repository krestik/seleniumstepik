import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    link = "https://SunInJuly.github.io/execute_script.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Считать значение для переменной x
    x_element = browser.find_element(By.ID, "input_value")
    x = x_element.text
    
    # 2. Посчитать математическую функцию от x
    y = calc(x)
    
    # 3. Ввести ответ в текстовое поле
    input_field = browser.find_element(By.ID, "answer")
    
    # Чтобы элементы не перекрывались футером, проскроллим страницу, чтобы поле ввода и остальные элементы были видны
    browser.execute_script("return arguments[0].scrollIntoView(true);", input_field)
    
    input_field.send_keys(y)
    
    # 4. Выбрать checkbox "I'm the robot"
    checkbox = browser.find_element(By.ID, "robotCheckbox")
    checkbox.click()
    
    # 5. Переключить radiobutton "Robots rule!"
    radiobutton = browser.find_element(By.ID, "robotsRule")
    radiobutton.click()
    
    # 6. Нажать на кнопку "Submit"
    button = browser.find_element(By.TAG_NAME, "button")
    
    # Дополнительно скроллим до кнопки "Submit", так как она может оставаться под футером
    browser.execute_script("return arguments[0].scrollIntoView(true);", button)
    button.click()
    
    # Переключение на алерт, чтобы скопировать число
    time.sleep(1)
    alert = browser.switch_to.alert
    print(alert.text)

finally:
    time.sleep(5)
    browser.quit()

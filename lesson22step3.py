from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

try:
    #link = "https://suninjuly.github.io/selects1.html"
    # Для проверки второго сайта раскомментируйте строку ниже и закомментируйте строку выше
    link = "https://suninjuly.github.io/selects2.html"
    
    browser = webdriver.Chrome()
    browser.get(link)

    # Поиск чисел и расчет суммы
    num1_element = browser.find_element(By.ID, "num1")
    num2_element = browser.find_element(By.ID, "num2")
    
    num1 = int(num1_element.text)
    num2 = int(num2_element.text)
    sum_result = str(num1 + num2) # Подсказка из задания: нужно передать строку!
    
    # Выбор в выпадающем списке значения, равного расчитанной сумме
    select = Select(browser.find_element(By.ID, "dropdown"))
    select.select_by_value(sum_result)
    
    # Нажатие кнопки "Submit"
    submit_button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_button.click()
    
    # Ожидание алерта и вывод ответа
    time.sleep(1) # небольшая задержка перед алертом
    alert = browser.switch_to.alert
    print(alert.text)

finally:
    # ожидание чтобы визуально оценить результаты прохождения скрипта
    time.sleep(5)
    # закрываем браузер после всех манипуляций
    browser.quit()

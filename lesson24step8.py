import math
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

link = "http://suninjuly.github.io/explicit_wait2.html"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    # Дождаться, когда цена дома уменьшится до $100
    # Используем WebDriverWait и EC.text_to_be_present_in_element
    price_wait = WebDriverWait(browser, 15).until(
        EC.text_to_be_present_in_element((By.ID, "price"), "$100")
    )

    # Нажать на кнопку "Book"
    book_button = browser.find_element(By.ID, "book")
    book_button.click()

    # Скроллим до капчи, если она не видна (обычно в этих задачах капча ниже)
    # browser.execute_script("window.scrollBy(0, 100);")

    # Решить математическую задачу
    x_element = browser.find_element(By.ID, "input_value")
    x = x_element.text
    y = calc(x)

    input_field = browser.find_element(By.ID, "answer")
    input_field.send_keys(y)

    submit_button = browser.find_element(By.ID, "solve")
    submit_button.click()

    # Ожидаем появления алерта с результатом
    time.sleep(1)
    alert = browser.switch_to.alert
    alert_text = alert.text
    print(f"Результат: {alert_text}")

finally:
    time.sleep(10)
    browser.quit()

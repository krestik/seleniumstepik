import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

class TestRegistration(unittest.TestCase):
    def test_registration1(self):
        link = "http://suninjuly.github.io/registration1.html"
        browser = webdriver.Chrome()
        browser.get(link)

        # Код, который заполняет обязательные поля
        input1 = browser.find_element(By.CSS_SELECTOR, "input.form-control.first[required]")
        input1.send_keys("Anastasiya")
        input2 = browser.find_element(By.CSS_SELECTOR, "input.form-control.second[required]")
        input2.send_keys("Begunova")
        input3 = browser.find_element(By.CSS_SELECTOR, "input.form-control.third[required]")
        input3.send_keys("ABmail@mail.ru")

        # Отправляем заполненную форму
        button = browser.find_element(By.CSS_SELECTOR, "button.btn")
        button.click()

        # Проверяем, что смогли зарегистрироваться
        time.sleep(1)
        welcome_text_elt = browser.find_element(By.TAG_NAME, "h1")
        welcome_text = welcome_text_elt.text

        # Закрываем браузер
        browser.quit()

        # Проверка с помощью assertEqual
        self.assertEqual("Congratulations! You have successfully registered!", welcome_text, "Registration 1 failed")

    def test_registration2(self):
        link = "http://suninjuly.github.io/registration2.html"
        browser = webdriver.Chrome()
        browser.get(link)

        # Код, который заполняет обязательные поля (здесь должно упасть по NoSuchElementException)
        input1 = browser.find_element(By.CSS_SELECTOR, "input.form-control.first[required]")
        input1.send_keys("Anastasiya")
        input2 = browser.find_element(By.CSS_SELECTOR, "input.form-control.second[required]")
        input2.send_keys("Begunova")
        input3 = browser.find_element(By.CSS_SELECTOR, "input.form-control.third[required]")
        input3.send_keys("ABmail@mail.ru")

        # Отправляем заполненную форму
        button = browser.find_element(By.CSS_SELECTOR, "button.btn")
        button.click()

        # Проверяем, что смогли зарегистрироваться
        time.sleep(1)
        welcome_text_elt = browser.find_element(By.TAG_NAME, "h1")
        welcome_text = welcome_text_elt.text

        # Закрываем браузер
        browser.quit()

        # Проверка с помощью assertEqual
        self.assertEqual("Congratulations! You have successfully registered!", welcome_text, "Registration 2 failed")

if __name__ == "__main__":
    unittest.main()

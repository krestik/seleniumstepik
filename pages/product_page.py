from .base_page import BasePage
from .locators import ProductPageLocators

class ProductPage(BasePage):
    def add_product_to_basket(self):
        button = self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON)
        button.click()

    # Метод, который вытаскивает название товара
    def get_product_name(self):
        assert self.is_element_present(*ProductPageLocators.PRODUCT_NAME), "Product name is not presented"
        return self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text

    # Метод, который вытаскивает цену товара
    def get_product_price(self):
        assert self.is_element_present(*ProductPageLocators.PRODUCT_PRICE), "Product price is not presented"
        return self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text

    # Проверка совпадения имени
    def should_be_message_about_adding(self, product_name):
        assert self.is_element_present(*ProductPageLocators.MESSAGE_ABOUT_ADDING), "Message about adding is not presented"
        message_name = self.browser.find_element(*ProductPageLocators.MESSAGE_ABOUT_ADDING).text
        assert product_name == message_name, f"Expected product name '{product_name}', but got '{message_name}'"

    # Проверка совпадения цены
    def should_be_message_basket_total(self, product_price):
        assert self.is_element_present(*ProductPageLocators.MESSAGE_BASKET_TOTAL), "Message about basket total is not presented"
        message_price = self.browser.find_element(*ProductPageLocators.MESSAGE_BASKET_TOTAL).text
        assert product_price == message_price, f"Expected price '{product_price}', but got '{message_price}'"
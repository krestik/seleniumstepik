from selenium.webdriver.common.by import By

class ProductPageLocators:
    ADD_TO_BASKET_BUTTON = (By.CSS_SELECTOR, ".btn-add-to-basket")
    
    # Локаторы для данных о товаре
    PRODUCT_NAME = (By.CSS_SELECTOR, "div.product_main h1")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "div.product_main .price_color")
    
    # Локаторы для сообщений об успехе
    MESSAGE_ABOUT_ADDING = (By.CSS_SELECTOR, "div#messages div:nth-child(1) div strong")
    MESSAGE_BASKET_TOTAL = (By.CSS_SELECTOR, "div#messages div:nth-child(3) div strong")
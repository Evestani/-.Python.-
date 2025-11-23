import datetime
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Product_page(Base):
    """Описание товара и добавление в корзину"""

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators (локаторы элементов)

    name_product_1 = "//h1[@class='product__title heading']"
    color_product_1 = "//img[@title='Tiffany']"
    price_product_1 = "//span[@class='product__price-cur']"
    add_cart = "//span[@class='add-cart-counter__btn-label']"
    transfer_cart = "//span[@class='add-cart-counter__detail-dop-text']"

    # Getters (поиск элемента на странице, с указанием локатора)

    def get_name_product_1(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.name_product_1)))

    def get_color_product_1(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.color_product_1)))

    def get_price_product_1(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.price_product_1)))

    def get_add_cart(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.add_cart)))

    def get_transfer_cart(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.transfer_cart)))

    # Actions (последовательность шагов взаимодействия с локаторами)

    def get_value_product_1(self):
        """Получение названия товара"""
        name_product_1 = self.get_name_product_1().text
        print(f"Get value product 1: {name_product_1}")

    def click_color_product_1(self):
        """Выбор цвета товара"""
        cp_1 = self.get_color_product_1()
        color_product_1 = cp_1.get_attribute('title')
        self.get_color_product_1().click()
        print(f"Click color product 1: {color_product_1}")

    def get_value_price_product_1(self):
        """Получение цены товара"""
        value_price_product_1 = self.get_price_product_1().text
        print(f"Get value price product 1: {value_price_product_1}")

    def get_screenshot(self):
        """Создание скриншота"""
        now_date = datetime.datetime.now().strftime("%Y.%m.%d-%H.%M.%S")
        name_screenshot = "screenshot " + now_date + ".png"
        self.driver.save_screenshot(f"screen/{name_screenshot}")
        print("Screenshot done")

    def click_add_cart(self):
        """Добавление в корзину"""
        self.get_add_cart().click()
        print("Click add cart")

    def click_transfer_cart(self):
        """Переход в корзину"""
        self.get_transfer_cart().click()
        print("Click transfer cart")

    # Methods (методы взаимодействия с локаторами)

    def select_products_1(self):
        """Добавление товара в корзину"""
        self.get_value_product_1()
        self.click_color_product_1()
        time.sleep(3)
        self.get_value_price_product_1()
        time.sleep(3)
        self.get_screenshot()
        self.click_add_cart()
        time.sleep(3)
        self.click_transfer_cart()

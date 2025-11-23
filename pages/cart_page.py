import datetime
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from base.base_class import Base


class Cart_page(Base):
    """Состав корзины и переход к оформлению заказа"""

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators (локаторы элементов)

    cart_product_1 = "//a[@class='item-title']"
    cart_price_product_1 = "//div[@class='item-total']"
    checkout_button = "//button[@class='button button_size-l button_wide']"
    menu = "//span[@class='icon icon-bars']"
    link_shop = "//a[@data-navigation-link='/']"

    # Getters (поиск элемента на странице, с указанием локатора)

    def get_cart_product_1(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.cart_product_1)))

    def get_cart_price_product_1(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.cart_price_product_1)))

    def get_checkout_button(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.checkout_button)))

    def get_menu(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.menu)))

    def get_link_shop(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.link_shop)))

    # Actions (последовательность шагов взаимодействия с локаторами)

    def get_cart_value_product_1(self):
        """Получение названия товара"""
        cart_value_product_1 = self.get_cart_product_1().text
        print(f"Get cart product 1: {cart_value_product_1}")

    def get_cart_value_price_product_1(self):
        """Получение цены товара"""
        cart_value_price_product_1 = self.get_cart_price_product_1().text
        print(f"Get cart price product 1: {cart_value_price_product_1 }")

    def get_screenshot(self):
        """Создание скриншота"""
        now_date = datetime.datetime.now().strftime("%Y.%m.%d-%H.%M.%S")
        name_screenshot = "screenshot " + now_date + ".png"
        self.driver.save_screenshot(f"screen/{name_screenshot}")
        print("Screenshot done")

    def click_checkout_button(self):
        """Переход к оформлению заказа"""
        self.get_checkout_button().click()
        print("Click checkout button")

    def click_menu(self):
        """Переход к меню на странице корзины"""
        self.get_menu().click()
        print("Click menu")

    def click_link_shop(self):
        """Переход обратно в магазин"""
        self.get_link_shop().click()
        print("Click link shop")


    # Methods (методы взаимодействия с локаторами)
    def product_confirmation(self):
        """Подтверждение состава корзины и переход к оформлению"""
        self.get_current_url()
        self.get_cart_value_product_1()
        self.get_cart_value_price_product_1()
        self.assert_price(self.get_cart_price_product_1(), "4 990 ₽")
        self.get_screenshot()
        self.click_checkout_button()

    def select_menu_shop(self):
        """Переход обратно на главную страницу магазина"""
        self.get_current_url()
        self.click_menu()
        self.click_link_shop()
        time.sleep(3)
        self.get_current_url()
        self.get_screenshot()
        self.assert_url('https://fitstars.shop/')

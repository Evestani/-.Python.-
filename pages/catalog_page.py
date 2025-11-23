import time

from selenium.webdriver.common.action_chains import ActionChains    #импорт класс ActionChains

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Catalog_page(Base):
    """Поиск и выбор товара из списка"""

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.actions = ActionChains(driver)  # создание экземпляра класса для перемещения по окну браузера

    # Locators (локаторы элементов)

    name_category_1 = "//a[@href='/collection/fitnes-nabory']"
    filters = "//button[@class='button button_size-m show-filter-btn js-show-filter']"
    select_range_price = "//span[contains(text(), 'Цена')]"
    slider = "//div[@class='noUi-handle noUi-handle-upper']"
    button_apply_filter = "//button[@class='button button_wide']"
    sort_products = "//div[@class='collection-sort']"
    select_sort_products = "//span[@class='collection-order__option-btn']"
    name_product_1 = "//a[contains(text(), 'Fitness Base')]"

    # Getters (поиск элемента на странице, с указанием локатора)
    def get_name_category_1(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.name_category_1)))

    def get_filters(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.filters)))

    def get_select_range_price(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.select_range_price)))

    def get_slider(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.slider)))

    def get_button_apply_filter(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.button_apply_filter)))

    def get_sort_products(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.sort_products)))

    def get_select_sort_products(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.select_sort_products)))

    def get_name_product_1(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.name_product_1)))

    # Actions (последовательность шагов взаимодействия с локаторами)

    def click_name_category_1(self):
        """Выбор категории"""
        name_category_1 = self.get_name_category_1().text
        self.get_name_category_1().click()
        print(f"Click category 1: {name_category_1}")

    def click_filters(self):
        """Перейти к фильтрам"""
        self.get_filters().click()
        print("Click filters")

    def click_select_range_price(self):
        """Выбрать фильтр по цене"""
        self.get_select_range_price().click()
        print("Click select range price")

    def get_value_slider(self):
        """Установить фильтр по цене с помощью ползунка"""
        self.get_slider()
        print("Get slider")

    def click_button_apply_filter(self):
        """Применить фильтр"""
        self.get_button_apply_filter().click()
        print("Click button apply filter")

    def click_sort_products(self):
        """Перейти к сортировке"""
        self.get_sort_products().click()
        print("Click sort products")

    def select_sort(self, select_sort_products):
        """Выбор параметра сортировки через дроп-даун"""
        self.get_select_sort_products().select(select_sort_products)   # обращение к экземпляру класса Select, для выбора по значению
        print("Select sort products")

    def click_name_product_1(self):
        """Выбор товара"""
        self.get_name_product_1().click()
        print("Click product 1")

    # Methods (методы взаимодействия с локаторами)

    def filter_product(self):
        """Выбор товара в каталоге"""
        self.get_current_url()
        self.click_name_category_1()
        self.click_filters()
        self.click_select_range_price()
        self.get_value_slider()
        time.sleep(3)
        self.actions.click_and_hold(self.get_slider()).move_by_offset(-200, 0).release().perform()  # перемещение выбранного элемента
        self.click_button_apply_filter()
        time.sleep(3)
        self.click_sort_products()
        self.select_sort("По возрастанию цены")
        time.sleep(10)
        self.click_name_product_1()

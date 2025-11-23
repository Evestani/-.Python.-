from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Main_page(Base):
    """Класс, представляющий страницу входа на сайте"""

    url = 'https://fitstars.shop//'

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators (локаторы элементов)

    main_word = "//div[@class='h2 special-products__title heading']"

    # Getters (поиск элемента на странице, с указанием локатора)

    def get_main_word(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.main_word)))

    # Methods (методы взаимодействия с локаторами)

    def login(self):
        """Открытие URL страницы входа"""
        self.driver.get(self.url)
        self.driver.maximize_window()
        self.get_current_url()
        self.assert_word(self.get_main_word(), 'Каталог')  # проверка по наличию требуемого слова

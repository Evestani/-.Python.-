from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pathlib import Path

from pages.cart_page import Cart_page
from pages.catalog_page import Catalog_page
from pages.main_page import Main_page
from pages.product_page import Product_page

options = Options()
# Отключить всплывающие уведомления (включая запросы на смену пароля)
prefs = {
    "profile.password_manager_enabled": False,  # Отключить менеджер паролей
    "credentials_enable_service": False,  # Отключить сервис сохранения паролей
    "profile.password_manager_leak_detection": False,  # Отключить сервис обнаружения утечки паролей
    "profile.default_content_setting_values.notifications": 2  # Запретить уведомления
}
options.add_experimental_option("prefs", prefs)


def test_link_shop(set_up):
    """Тест по возврату на главную страницу магазина."""

    # Отключение логирования
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    # Текущая директория скрипта
    current_dir = Path(__file__).parent
    # Путь к драйверу от корня проекта
    service = Path(__file__).parent.parent/'drivers'/'chromedriver.exe'
    # Инициализация драйвера
    driver = webdriver.Chrome(options=options)

    mp = Main_page(driver)
    mp.login()  # Открытие URL страницы магазина

    ctp = Catalog_page(driver)
    ctp.filter_product()  # Выбор товара в каталоге

    pp = Product_page(driver)
    pp.select_products_1()  # Переход к описанию товара и добавление в корзину

    cp = Cart_page(driver)
    cp.select_menu_shop()  # Возврат обратно на главную страницу магазина со страницы корзины

    driver.quit()  # Закрытие браузера

import datetime
import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base_class import Base


class Order_page(Base):
    """Оформление и подтверждение заказа"""

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators (локаторы элементов)

    order_product_1 = "//div[@class='co-basket_item-description']"
    order_price_product_1 = "//div[@id='items_price']"
    first_name = "//input[@id='client_contact_name']"
    last_name = "//input[@id='client_surname']"
    contact_tel = "//input[@class='co-input-field co-input-phone js-input-field']"
    email = "//input[@id='client_email']"
    locality = "//input[@id='shipping_address_full_locality_name']"
    drop_locality = "//span[@class='tt-dropdown-menu']"
    street = "//input[@id='shipping_address_street']"
    number_house = "//input[@id='shipping_address_house']"
    number_flat = "//input[@id='shipping_address_flat']"
    order_comment = "//textarea[@class='co-input-field js-input-field']"
    delivery_price = "//div[@id='delivery_price']"
    total_order_amount = "//div[@id='total_price']"
    payment_sberpay = "//label[@for='order_payment_gateway_id_6158220']"
    check_approval = "//span[@class='co-input-information co-toggable_field-information']"
    continue_button = "//button[@id='create_order']"

    # Getters (поиск элемента на странице, с указанием локатора)

    def get_order_product_1(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.order_product_1)))

    def get_order_price_product_1(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.order_price_product_1)))

    def get_first_name(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.first_name)))

    def get_last_name(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.last_name)))

    def get_contact_tel(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.contact_tel)))

    def get_email(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.email)))

    def get_locality(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.locality)))

    def get_drop_locality(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.drop_locality)))

    def get_street(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.street)))

    def get_number_house(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.number_house)))

    def get_number_flat(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.number_flat)))

    def get_order_comment(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.order_comment)))

    def get_delivery_price(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.delivery_price)))

    def get_total_order_amount(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.total_order_amount)))

    def get_payment_sberpay(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.payment_sberpay)))

    def get_check_approval(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.check_approval)))

    def get_continue_button(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.continue_button)))

    # Actions (последовательность шагов взаимодействия с локаторами)

    def get_order_product(self):
        """Получение названия товара"""
        order_product_1 = self.get_order_product_1().text
        print(f"Get order product 1: {order_product_1}")

    def get_order_price_product(self):
        """Получение цены товара"""
        order_price_product_1 = self.get_order_price_product_1().text
        print(f"Get order price product 1: {order_price_product_1}")

    def get_screenshot(self):
        """Создание скриншота"""
        now_date = datetime.datetime.now().strftime("%Y.%m.%d-%H.%M.%S")
        name_screenshot = "screenshot " + now_date + ".png"
        self.driver.save_screenshot(f"screen/{name_screenshot}")
        print("Screenshot done")

    def input_first_name(self, first_name):
        """Ввод имени Получателя"""
        self.get_first_name().send_keys(first_name)
        print("Input first name")

    def input_last_name(self, last_name):
        """Ввод фамилии Получателя"""
        self.get_last_name().send_keys(last_name)
        print("Input last name")

    def input_contact_tel(self, contact_tel):
        """Ввод контактного телефона"""
        self.get_contact_tel().send_keys(contact_tel)
        print("Input contact tel")

    def input_email(self, email):
        """Ввод email"""
        self.get_email().send_keys(email)
        print("Input email")

    def input_locality(self, locality):
        """Ввод адреса доставки: населенный пункт"""
        self.get_locality().send_keys(Keys.CONTROL + "a")  # выделяем содержимое поля
        self.get_locality().send_keys(Keys.DELETE)  # удаляем выделенный текст
        self.get_locality().send_keys(locality)
        print("Input locality")

    def select_drop_locality(self, drop_locality):
        """Выбор адреса доставки из выпадающего списка: населенный пункт"""
        self.get_drop_locality().select(drop_locality)  # обращение к экземпляру класса Select, для выбора по значению
        self.get_drop_locality().click()
        print("Select drop locality")

    def input_street(self, street):
        """Ввод адреса доставки: улица"""
        self.get_street().send_keys(street)
        print("Input street")

    def input_number_house(self, number_house):
        """Ввод адреса доставки: номер дома"""
        self.get_number_house().send_keys(number_house)
        print("Input number house")

    def input_number_flat(self, number_flat):
        """Ввод адреса доставки: номер квартиры"""
        self.get_number_flat().send_keys(number_flat)
        print("Input number flat")

    def input_order_comment(self, order_comment):
        """Ввод комментария к заказу"""
        self.get_order_comment().send_keys(order_comment)
        print("Input order comment")

    def get_cost_delivery(self):
        """Получить стоимость доставки"""
        delivery_price = self.get_delivery_price().text
        print(f"Get cost delivery: {delivery_price}")

    def get_total_amount(self):
        """Получить и сравнить общую стоимость заказа с ожидаемой суммой"""
        order_price_product = self.get_order_price_product_1().text
        order_product = int(order_price_product.replace(" ", "").replace("₽", ""))
        print(f"Get value cost product: {order_product}")
        delivery_price = self.get_delivery_price().text
        delivery = int(delivery_price.replace(" ", "").replace("₽", ""))
        print(f"Get value cost delivery: {delivery}")
        total_amount = self.get_total_order_amount().text
        summary_total = int(total_amount.replace(" ", "").replace("₽", ""))
        print(f"Get value total amount: {summary_total}")
        expected_total = order_product + delivery
        assert summary_total == expected_total, f"Error. Expected: {expected_total}, received: {summary_total}"
        print(f"Good value total amount")

    def click_payment_sberpay(self):
        """Выбор способа оплаты"""
        self.get_payment_sberpay().click()
        print("Click payment_sberpay")

    def is_selected_check_approval(self):
        """Подтвердить согласие на обработку данных"""
        self.get_check_approval().is_selected()
        print("Is selected check approval")

    def click_continue_button(self):
        """Подтвердить заказ"""
        self.get_continue_button().click()
        print("Click continue button")

    # Methods

    def input_information(self):
        """Информация о заказе и переход к подтверждению"""
        self.get_current_url()
        self.get_order_product()
        self.assert_word(self.get_order_product_1(), "Fitness Base (Tiffany)")
        self.get_order_price_product()
        self.assert_price(self.get_order_price_product_1(), "4 990 ₽")
        self.get_screenshot()
        self.input_first_name("Ivan")
        self.input_last_name("Ivanov")
        self.input_contact_tel("+71234567890")
        self.input_email("test@yandex.ru")
        self.input_locality("новосиб")
        time.sleep(3)
        self.select_drop_locality("г Новосибирск, Новосибирская обл.")
        time.sleep(3)
        self.input_street("ул Ленина")
        self.input_number_house("128")
        self.input_number_flat("244")
        self.input_order_comment("Позвонить перед доставкой")
        time.sleep(5)
        self.get_cost_delivery()
        self.get_screenshot()
        self.get_total_amount()
        self.click_payment_sberpay()
        self.is_selected_check_approval()
        self.click_continue_button()

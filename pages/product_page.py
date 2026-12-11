
from .base_page import BasePage
from .locators import ProductPageLocators
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductPage(BasePage):

    def add_to_basket(self):
        button = self.browser.find_element(
            *ProductPageLocators.ADD_TO_BASKET_BUTTON
        )
        button.click()

    def get_product_name(self):
        return self.browser.find_element(
            *ProductPageLocators.PRODUCT_NAME
        ).text

    def get_product_price(self):
        return self.browser.find_element(
            *ProductPageLocators.PRODUCT_PRICE
        ).text

    def get_success_message(self):
        WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located(
                ProductPageLocators.SUCCESS_MESSAGE
            )
        )
        element = self.browser.find_element(
            *ProductPageLocators.SUCCESS_MESSAGE
        )
        message = element.find_element(
            By.XPATH, "./ancestor::div[contains(@class, 'alert')]"
        )
        print("SUCCESS HTML:", message.get_attribute("outerHTML"))
        print("SUCCESS TEXT:", message.text)
        return message.text

    def get_basket_price(self):
        WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located(
                ProductPageLocators.BASKET_PRICE
            )
        )
        return self.browser.find_element(
            By.CSS_SELECTOR, ".basket-mini"
        ).text.split("£")[1].split()[0]

    def should_be_same_product_name(self, product_name):
        WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located(
                ProductPageLocators.SUCCESS_MESSAGE
            )
        )
        success_name = self.browser.find_element(
            *ProductPageLocators.SUCCESS_MESSAGE
        ).text

        assert success_name == product_name, (
            f"Success message name '{success_name}' "
            f"is not equal to page name '{product_name}'"
        )

    def should_be_same_price(self, product_price):
        basket_price = self.get_basket_price()

        assert basket_price == product_price.replace("£", ""), (
            f"Basket price {basket_price} "
            f"is not equal to product price {product_price}"
        )

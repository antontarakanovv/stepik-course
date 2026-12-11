from .base_page import BasePage
from selenium.webdriver.common.by import By


class BasketPage(BasePage):
    EMPTY_BASKET_MESSAGE = (
        By.CSS_SELECTOR,
        "#content_inner p"
    )

    BASKET_ITEMS = (
        By.CSS_SELECTOR,
        ".basket-items"
    )

    def should_be_empty(self):
        assert self.is_not_element_present(*self.BASKET_ITEMS), (
            "Basket is not empty"
        )

    def should_be_empty_message(self):
        message = self.browser.find_element(
            *self.EMPTY_BASKET_MESSAGE
        ).text

        assert "Your basket is empty" in message, (
            "Empty basket message is not presented"
        )
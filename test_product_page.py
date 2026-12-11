import pytest
import time

from pages.product_page import ProductPage
from pages.login_page import LoginPage
from pages.locators import ProductPageLocators


@pytest.mark.parametrize('link', [
    "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer0",
    "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer1",
    "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer2",
    "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer3",
    "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer4",
    "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer5",
    "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer6",
    pytest.param(
        "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer7",
        marks=pytest.mark.xfail(
            reason="Product name in success message contains extra word 'book'"
        ),
    ),
    "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer8",
    "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=offer9"
])
def test_guest_can_add_product_to_basket(browser, link):
    browser.delete_all_cookies()

    page = ProductPage(browser, link)
    page.open()

    product_name = page.get_product_name()
    product_price = page.get_product_price()

    page.add_to_basket()
    page.solve_quiz_and_get_code()

    page.should_be_same_product_name(product_name)
    page.should_be_same_price(product_price)


class TestUserAddToBasketFromProductPage:

    @pytest.fixture(scope="function", autouse=True)
    def setup(self, browser):
        browser.delete_all_cookies()

        email = str(time.time()) + "@fakemail.org"
        password = "test_password"

        link = "https://selenium1py.pythonanywhere.com/en-gb/accounts/login/"

        page = LoginPage(browser, link)
        page.open()

        page.should_be_register_form()
        page.register_new_user(email, password)
        page.should_be_authorized_user()

    def test_user_cant_see_success_message(self, browser):
        link = "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"

        page = ProductPage(browser, link)
        page.open()

        assert page.is_not_element_present(
            *ProductPageLocators.SUCCESS_MESSAGE
        ), "Success message is presented, but should not be"

    def test_user_can_add_product_to_basket(self, browser):
        link = "https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"

        page = ProductPage(browser, link)
        page.open()

        product_name = page.get_product_name()
        product_price = page.get_product_price()

        page.add_to_basket()

        page.should_be_same_product_name(product_name)
        page.should_be_same_price(product_price)

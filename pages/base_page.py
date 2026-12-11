from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import NoAlertPresentException
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import math

from .locators import BasePageLocators


class BasePage:

    def __init__(self, browser, url, timeout=10):
        self.browser = browser
        self.url = url

    def open(self):
        self.browser.get(self.url)

    def is_element_present(self, how, what):
        try:
            self.browser.find_element(how, what)
        except NoSuchElementException:
            return False
        return True

    def solve_quiz_and_get_code(self):
        alert = self.browser.switch_to.alert
        x = alert.text.split(" ")[2]
        print("x =", x)

        answer = str(math.log(abs(12 * math.sin(float(x)))))
        print("answer =", answer)

        alert.send_keys(answer)
        alert.accept()

        try:
            alert = self.browser.switch_to.alert
            alert_text = alert.text
            print(f"Your code: {alert_text}")
            alert.accept()
        except NoAlertPresentException:
            print("No second alert presented")

    def is_not_element_present(self, how, what, timeout=4):
        try:
            WebDriverWait(self.browser, timeout).until(
                EC.presence_of_element_located((how, what))
            )
        except TimeoutException:
            return True
        return False

    def is_disappeared(self, how, what, timeout=4):
        try:
            WebDriverWait(self.browser, timeout).until(
                EC.invisibility_of_element_located((how, what))
            )
        except TimeoutException:
            return False
        return True

    def go_to_basket(self):
        self.browser.find_element(
            *BasePageLocators.BASKET_LINK
        ).click()

    def should_be_authorized_user(self):
        WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located(
                BasePageLocators.USER_ICON
            ),
            message="User icon is not presented, probably unauthorised user"
        )

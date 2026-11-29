from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators import Locators
from urls import MAIN_URL


class TestLogin:

    def test_login_via_login_to_account_button_on_main(self, driver, user):
        driver.find_element(*Locators.LOGIN_TO_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.LOGIN_BUTTON))
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(user["email"])
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(user["password"])
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.ORDER_BUTTON))
        assert driver.current_url == MAIN_URL

        driver.quit()

    def test_login_via_personal_account_button(self, driver, user):
        driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.LOGIN_BUTTON))
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(user["email"])
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(user["password"])
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.ORDER_BUTTON))
        assert driver.current_url == MAIN_URL

        driver.quit()

    def test_login_via_button_in_registration_form(self, driver, user):
        driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.REGISTER_LINK)).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.LOGIN_LINK)).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.LOGIN_BUTTON))
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(user["email"])
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(user["password"])
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.ORDER_BUTTON))
        assert driver.current_url == MAIN_URL

        driver.quit()

    def test_login_via_button_in_password_recovery_form(self, driver, user):
        driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.FORGOT_PASSWORD_LINK)).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.LOGIN_LINK)).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.LOGIN_BUTTON))
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(user["email"])
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(user["password"])
        driver.find_element(*Locators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.ORDER_BUTTON))
        assert driver.current_url == MAIN_URL

        driver.quit()
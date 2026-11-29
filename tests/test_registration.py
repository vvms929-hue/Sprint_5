from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from generators import generate_login, generate_password
from locators import Locators
from urls import LOGIN_URL


class TestRegistration:

    def test_registration_success(self, driver):
        driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.REGISTER_LINK)).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.NAME_INPUT)).send_keys("Нурсултан")
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(generate_login())
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys(generate_password())
        driver.find_element(*Locators.REGISTER_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.LOGIN_BUTTON))
        assert driver.current_url == LOGIN_URL

        driver.quit()

    def test_registration_incorrect_password_shows_error(self, driver):
        driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.REGISTER_LINK)).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.NAME_INPUT)).send_keys("Нурсултан")
        driver.find_element(*Locators.EMAIL_INPUT).send_keys(generate_login())
        driver.find_element(*Locators.PASSWORD_INPUT).send_keys("12345")
        driver.find_element(*Locators.REGISTER_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.PASSWORD_ERROR))
        assert driver.find_element(*Locators.PASSWORD_ERROR).text == "Некорректный пароль"

        driver.quit()
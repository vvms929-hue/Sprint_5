import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from generators import generate_login, generate_password
from locators import Locators
from urls import MAIN_URL


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(MAIN_URL)
    return driver


@pytest.fixture
def user(driver):
    email = generate_login()
    password = generate_password()

    driver.find_element(*Locators.PERSONAL_ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.REGISTER_LINK)).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.NAME_INPUT)).send_keys("Нурсултан")
    driver.find_element(*Locators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*Locators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*Locators.REGISTER_BUTTON).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(Locators.LOGIN_BUTTON))

    driver.get(MAIN_URL)
    return {"email": email, "password": password}
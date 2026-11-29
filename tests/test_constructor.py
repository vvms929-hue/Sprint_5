from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators import Locators


class TestConstructor:

    def test_go_to_buns_section(self, driver):
        driver.find_element(*Locators.SAUCES_TAB).click()
        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element(Locators.CURRENT_TAB, "Соусы"))

        driver.find_element(*Locators.BUNS_TAB).click()

        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element(Locators.CURRENT_TAB, "Булки"))
        assert driver.find_element(*Locators.CURRENT_TAB).text == "Булки"

        driver.quit()

    def test_go_to_sauces_section(self, driver):
        driver.find_element(*Locators.SAUCES_TAB).click()

        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element(Locators.CURRENT_TAB, "Соусы"))
        assert driver.find_element(*Locators.CURRENT_TAB).text == "Соусы"

        driver.quit()

    def test_go_to_fillings_section(self, driver):
        driver.find_element(*Locators.FILLINGS_TAB).click()

        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element(Locators.CURRENT_TAB, "Начинки"))
        assert driver.find_element(*Locators.CURRENT_TAB).text == "Начинки"

        driver.quit()
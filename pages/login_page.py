import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = 'https://www.saucedemo.com/'

    USERNAME = (By.ID, 'user-name')
    PASSWORD = (By.ID, 'password')
    LOGIN_BUTTON = (By.ID, 'login-button')
    ERRORS = (By.TAG_NAME, 'h3')

    def __init__(self, driver, timeout=3):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    @allure.step('Открыть страницу логина')
    def open(self):
        self.driver.get(self.URL)

    @allure.step('Ввести логин: {username} и пароль')
    def login(self, username, password):
        self.driver.find_element(*self.USERNAME).send_keys(username)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    @allure.step('Отчистить поля логин и пароль')
    def clear_fields(self):
        self.driver.find_element(*self.USERNAME).clear()
        self.driver.find_element(*self.PASSWORD).clear()

    @allure.step('Получение текста с ошибкой')
    def get_error_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERRORS)).text
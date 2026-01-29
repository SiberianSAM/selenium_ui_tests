import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    HEADER = (By.CLASS_NAME, 'header_container')

    def __init__(self, driver, timeout=3):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    @allure.step('Проверить, что страница inventory открыта')
    def is_opened(self):
        self.wait.until(EC.visibility_of_element_located(self.HEADER))
        return True

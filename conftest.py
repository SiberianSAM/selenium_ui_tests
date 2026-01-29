import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import requests
import os



# Проверка доступности ресурса
@pytest.fixture(scope='session', autouse=True)
def check_website_availability():
    url = 'https://www.saucedemo.com/'
    try:
        response = requests.get(url, timeout=3)
        if response.status_code != 200:
            pytest.skip(f'Сайт недоступен. Код ответа: {response.status_code}')
    except requests.RequestException as e:
        pytest.skip(f'Сайт недоступен. Ошибка: {e}')


@pytest.fixture(scope='session')
def driver(check_website_availability):

    """Локальный запуск"""

    # # Явный путь к Chrome
    # chrome_options = Options()
    # chrome_options.binary_location = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    #
    # # Явный путь к chromedriver
    # service = Service('/usr/local/bin/chromedriver')
    #
    # # Подключить драйвер хрома
    # driver = webdriver.Chrome(service=service, options=chrome_options)

    """Подключение к Selenium по URL"""

    selenium_url = os.getenv(
        'SELENIUM_URL',
        'http://selenium:4444/wd/hub'
    )

    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')

    driver = webdriver.Remote(
        command_executor=selenium_url,
        options=options
    )

    yield driver

    driver.quit()
import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@allure.title('Успешный логин')
def test_success_login(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    with allure.step('Открыть страницу логина'):
        login_page.open()

    with allure.step('Выполнить логин и пароль'):
        login_page.login('standard_user', 'secret_sauce')

    with allure.step('Проверить успешный вход'):
        assert inventory_page.is_opened()


@allure.title('Неверный пароль')
def test_wrong_password(driver):
    login_page = LoginPage(driver)

    with allure.step('Открыть страницу логина'):
        login_page.open()

    with allure.step('Ввести логин и НЕВЕРНЫЙ пароль'):
        login_page.login('standard_user', 'sauce')

    with allure.step('Проверить появление сообшения об ошибке'):
        assert login_page.get_error_text() == \
            'Epic sadface: Username and password do not match any user in this service'

@allure.title('Заблокированный пользователь')
def test_locked_out_user(driver):
    login_page = LoginPage(driver)

    with allure.step('Открыть страницу логина'):
        login_page.open()

    with allure.step('Ввести логин и пароль заблокированного пользователя'):
        login_page.login('locked_out_user', 'secret_sauce')

    with allure.step('Проверить появление сообшения об ошибке'):
        assert login_page.get_error_text() == \
            'Epic sadface: Sorry, this user has been locked out.'


@allure.title('Логин с пустыми полями')
def test_empty_fields(driver):
    login_page = LoginPage(driver)

    with allure.step('Открыть страницу логина'):
        login_page.open()

    with allure.step('Отчистить поля ввода и нажать Login'):
        login_page.clear_fields()
    login_page.login('', '')

    with allure.step('Проверить появление сообщения об ошибке'):
        assert login_page.get_error_text() == 'Epic sadface: Username is required'


@allure.title('Долгая задержка при логине')
def test_possible_delays(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    with allure.step('Открыть страницу логина'):
        login_page.open()
    with allure.step('Ввести логин и пароль'):
        login_page.login('performance_glitch_user', 'secret_sauce')
    with allure.step('Проверить доступность страницы после длительной загрузки'):
        assert inventory_page.is_opened()

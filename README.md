# Установить актуальньную версию дравера
brew update
brew install chromedriver
brew install allure

# Снять карантин с файла (macOS/Linux)
sudo xattr -d com.apple.quarantine /usr/local/bin/chromedriver

# Запуск тестов
pytest tests/test_authorization.py -v

# Запуск тестов  с параметрами для создания отчета allure
pytest tests/tests_authorization.py -v --alluredir=allure-results

# Запуск веб-сервера allure
allure serve allure-results 

# Сбор контейнера и запуск
docker-compose up --build

# Остановка контейнера
docker-compose down

# Посомтореть логи по рез-там тестов
docker-compose logs tests
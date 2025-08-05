Тестирвуемые методы

Опен Апи  https://petstore.swagger.io/#/store/getInventory

curl --location --request POST 'https://petstore.swagger.io/v2/pet' \
--header 'accept: application/json' \
--header 'Content-Type: application/json' \
--data ''


curl --location 'https://petstore.swagger.io/v2/store/inventory' \
--header 'accept: application/json'



1) Установить питон
2) Удалить текущее Виртуальное окружение Venv1
3) Создать свое Виртуальное окружаение
4)Установить Зависимости с requiremetts.txt
5) запустить проект

pytest --alluredir=allure-results    => Запуск теста
allure serve allure-results.         => Генерация Алюр отчета



1. clients/
base_client.py
Базовый клиент для отправки запросов  (Апи клиент_)
Здесь настраивается базовый URL и общие методы работы с API.

pet_client.py
Клиент для работы с Pet API.
Использует base_client.py и добавляет методы, например create_pet, get_pet, delete_pet.

2. data/ – Тестовые данные
pet_data.py
create_pet_payload() - функиця возвращет тело для запроса на создание питомцев
Здесь удобно хранить разные наборы данных, чтобы тесты не были «захардкожены».

3. tests/
pets/
Тесты для Pet API
store/
Тесты для Store API

Все тесты используют фикстуру pet_client из conftest.py, чтобы удобно работать с API.

4. conftest.py – Общие фикстуры для тестов
Создает клиента (pet_client)


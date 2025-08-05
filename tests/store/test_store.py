import allure

@allure.feature("Store API")
@allure.story("Get inventory")
@allure.title("Получение инвентаря магазина возвращает 200 и непустой ответ")
def test_get_inventory(pet_client):
    with allure.step("Отправка GET запроса на /store/inventory"):
        response = pet_client.get("/store/inventory")

    with allure.step("Проверка статус кода"):
        assert response.status_code == 200

    with allure.step("Проверка что тело ответа не пустое"):
        json_data = response.json()
        assert isinstance(json_data, dict)
        assert len(json_data) > 0

    allure.attach(
        response.text,
        name="Inventory Response",
        attachment_type=allure.attachment_type.JSON
    )

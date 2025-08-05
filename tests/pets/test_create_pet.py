from data.pet_data import create_pet_payload
import allure


@allure.feature("Pet API")
@allure.story("Create pet")
@allure.title("Создание питомца с корректными данными")
def test_create_pet(pet_client):
    payload = create_pet_payload(name="doggie", status="available")
    with allure.step("Отправка пост запроса на создание питомца"):
        response = pet_client.create_pet(payload)
        allure.attach(str(payload), name="Request Body", attachment_type=allure.attachment_type.JSON)
        allure.attach(response.text, name="Response Body", attachment_type=allure.attachment_type.JSON)

    with allure.step("Проверка статус кода"):
        assert response.status_code == 200, f"Unexpected status: {response.status_code}"

    with allure.step("Проверка тела ответа"):
        response_data = response.json()
        assert response_data["name"] == payload["name"]
        assert response_data["status"] == payload["status"]
        assert "id" in response_data


@allure.feature("Pet API")
@allure.story("Create pet negativecase")
@allure.title("Создание питопца с запросом без тела")
def test_create_pet_without_body(pet_client):
    payload = None

    with allure.step("Отправка POST запроса без тела"):
        response = pet_client.create_pet(payload)
        allure.attach("No body", name="Request Body", attachment_type=allure.attachment_type.TEXT)
        allure.attach(response.text, name="Response Body", attachment_type=allure.attachment_type.JSON)
    with allure.step("Проверка статус кода"):
        assert response.status_code == 405, f"Unexpected status: {response.status_code}"
    with allure.step("Проверка тела ответа"):
        json_data = response.json()
        assert json_data["message"] == "no data"
        assert json_data["code"] == 405

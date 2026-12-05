import allure
import pytest
import requests
from urls import Urls


@allure.suite("Создание пользователя")
class TestCreateUser:

    @allure.title("Успешное создание уникального пользователя")
    def test_create_unique_user_success(self, user_payload):
        payload, created_tokens = user_payload

        response = requests.post(Urls.REGISTER_USER, json=payload)
        body = response.json()

        if body.get("accessToken"):
            created_tokens.append(body["accessToken"])

        assert response.status_code == 200
        assert body["success"] is True
        assert "accessToken" in body
        assert "refreshToken" in body
        assert body["user"]["email"] == payload["email"]
        assert body["user"]["name"] == payload["name"]

    @allure.title("Ошибка при создании уже зарегистрированного пользователя")
    def test_create_existing_user_fails(self, created_user):
        payload, _ = created_user

        response = requests.post(Urls.REGISTER_USER, json=payload)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] is False
        assert body["message"] == "User already exists"

    @allure.title("Ошибка при создании пользователя без одного из обязательных полей")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_required_field_fails(self, user_payload, missing_field):
        payload, _ = user_payload
        incomplete_payload = payload.copy()
        del incomplete_payload[missing_field]

        response = requests.post(Urls.REGISTER_USER, json=incomplete_payload)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] is False
        assert body["message"] == "Email, password and name are required fields"

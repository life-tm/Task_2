import allure
import pytest
import requests
from urls import Urls


@allure.suite("Логин пользователя")
class TestLoginUser:

    @allure.title("Успешная авторизация существующего пользователя")
    def test_login_existing_user_success(self, created_user):
        payload, _ = created_user
        login_data = {
            "email": payload["email"],
            "password": payload["password"],
        }

        response = requests.post(Urls.LOGIN_USER, json=login_data)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert "accessToken" in body
        assert "refreshToken" in body
        assert body["user"]["email"] == payload["email"]

    @allure.title("Ошибка авторизации с неверным логином или паролем")
    @pytest.mark.parametrize(
        "wrong_field, wrong_value",
        [
            ("email", "non_existent_user_12345@yandex.ru"),
            ("password", "wrong_password_12345"),
        ],
    )
    def test_login_with_invalid_credentials_fails(self, created_user, wrong_field, wrong_value):
        payload, _ = created_user
        login_data = {
            "email": payload["email"],
            "password": payload["password"],
        }
        login_data[wrong_field] = wrong_value

        response = requests.post(Urls.LOGIN_USER, json=login_data)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] is False
        assert body["message"] == "email or password are incorrect"

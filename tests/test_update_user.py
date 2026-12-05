import allure
import pytest
import requests
from urls import Urls


@allure.suite("Изменение данных пользователя")
class TestUpdateUser:

    @allure.title("Успешное изменение любого поля авторизованного пользователя")
    @pytest.mark.parametrize(
        "field, new_value",
        [
            ("email", "updated_unique_email_99@yandex.ru"),
            ("name", "UpdatedUserName"),
            ("password", "NewStrongPassword123"),
        ],
    )
    def test_update_user_authorized_success(self, created_user, field, new_value):
        payload, access_token = created_user
        update_data = {field: new_value}

        response = requests.patch(
            Urls.USER_DATA,
            headers={"Authorization": access_token},
            json=update_data,
        )
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        if field in ("email", "name"):
            assert body["user"][field] == new_value
        else:
            # Для пароля проверяем успешный логин с новым паролем
            login_resp = requests.post(
                Urls.LOGIN_USER,
                json={"email": payload["email"], "password": new_value},
            )
            assert login_resp.status_code == 200

    @allure.title("Ошибка при попытке изменить любое поле без авторизации")
    @pytest.mark.parametrize(
        "field, new_value",
        [
            ("email", "unauth_email_99@yandex.ru"),
            ("name", "UnauthUserName"),
            ("password", "UnauthPassword123"),
        ],
    )
    def test_update_user_unauthorized_fails(self, created_user, field, new_value):
        _, _ = created_user
        update_data = {field: new_value}

        response = requests.patch(Urls.USER_DATA, json=update_data)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] is False
        assert body["message"] == "You should be authorised"

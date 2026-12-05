import allure
import requests
from urls import Urls


@allure.suite("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и валидными ингредиентами")
    def test_create_order_authorized_with_ingredients_success(self, created_user, valid_ingredients):
        _, access_token = created_user

        response = requests.post(
            Urls.ORDERS,
            headers={"Authorization": access_token},
            json={"ingredients": valid_ingredients},
        )
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert "name" in body
        assert "number" in body["order"]

    @allure.title("Создание заказа без авторизации с валидными ингредиентами")
    def test_create_order_unauthorized_with_ingredients_success(self, valid_ingredients):
        response = requests.post(
            Urls.ORDERS,
            json={"ingredients": valid_ingredients},
        )
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert "name" in body
        assert "number" in body["order"]

    @allure.title("Ошибка при создании заказа без ингредиентов")
    def test_create_order_without_ingredients_fails(self, created_user):
        _, access_token = created_user

        response = requests.post(
            Urls.ORDERS,
            headers={"Authorization": access_token},
            json={"ingredients": []},
        )
        body = response.json()

        assert response.status_code == 400
        assert body["success"] is False
        assert body["message"] == "Ingredient ids must be provided"

    @allure.title("Ошибка 500 при создании заказа с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash_fails(self, created_user):
        _, access_token = created_user

        response = requests.post(
            Urls.ORDERS,
            headers={"Authorization": access_token},
            json={"ingredients": ["invalid_hash_12345"]},
        )

        assert response.status_code == 500

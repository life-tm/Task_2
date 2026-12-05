import allure
import requests
from urls import Urls


@allure.suite("Получение заказов конкретного пользователя")
class TestGetUserOrders:

    @allure.title("Получение списка заказов авторизованного пользователя")
    def test_get_orders_authorized_user_success(self, created_user, valid_ingredients):
        _, access_token = created_user
        headers = {"Authorization": access_token}

        # Создаём заказ, чтобы убедиться, что он вернётся в списке пользователя
        create_resp = requests.post(
            Urls.ORDERS,
            headers=headers,
            json={"ingredients": valid_ingredients},
        )
        created_order_number = create_resp.json()["order"]["number"]

        response = requests.get(Urls.ORDERS, headers=headers)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert isinstance(body["orders"], list)
        assert any(order["number"] == created_order_number for order in body["orders"])

    @allure.title("Ошибка при получении списка заказов без авторизации")
    def test_get_orders_unauthorized_user_fails(self):
        response = requests.get(Urls.ORDERS)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] is False
        assert body["message"] == "You should be authorised"

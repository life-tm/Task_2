import pytest
import requests
from helpers import generate_user_data
from urls import Urls


@pytest.fixture
def user_payload():
    """Генерирует данные нового пользователя и удаляет его после теста, если он был создан."""
    payload = generate_user_data()
    created_tokens = []

    yield payload, created_tokens

    for token in created_tokens:
        requests.delete(Urls.USER_DATA, headers={"Authorization": token})


@pytest.fixture
def created_user():
    """Создаёт нового пользователя перед тестом и удаляет после завершения."""
    payload = generate_user_data()
    response = requests.post(Urls.REGISTER_USER, json=payload)
    access_token = response.json().get("accessToken")

    yield payload, access_token

    if access_token:
        requests.delete(Urls.USER_DATA, headers={"Authorization": access_token})


@pytest.fixture
def valid_ingredients():
    """Получает актуальные хеши ингредиентов из API."""
    response = requests.get(Urls.INGREDIENTS)
    ingredients_data = response.json().get("data", [])
    return [item["_id"] for item in ingredients_data[:2]]

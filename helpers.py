import uuid


def generate_user_data() -> dict:
    unique_id = uuid.uuid4().hex[:8]
    return {
        "email": f"test_user_{unique_id}@yandex.ru",
        "password": f"pass_{unique_id}",
        "name": f"User_{unique_id}",
    }

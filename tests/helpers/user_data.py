from datetime import datetime
import requests

BASE_URL = "https://stellarburgers.education-services.ru/api"

def generate_unique_user():
    """Генерирует уникальные данные пользователя."""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S%f")
    return {
        "email": f"user_{timestamp}@test.com",
        "password": f"pass_{timestamp}",
        "name": f"Name_{timestamp}"
    }

def get_existing_user():
    """Возвращает данные существующего пользователя."""
    # Создаем уникального пользователя для тестов
    user = generate_unique_user()
    response = requests.post(f"{BASE_URL}/auth/register", json=user)
    if response.status_code == 200:
        return user
    # Если не удалось создать, возвращаем fallback данные
    return {
        "email": "existing_user@test.com",
        "password": "existing_password",
        "name": "Existing Name"
    }

def get_valid_ingredient_hashes():
    """Получает актуальные хеши ингредиентов через API."""
    response = requests.get(f"{BASE_URL}/ingredients")
    if response.status_code == 200:
        ingredients = response.json().get("data", [])
        # Берем первые два ингредиента для тестов
        if len(ingredients) >= 2:
            return [ingredients[0]["_id"], ingredients[1]["_id"]]
    # Fallback на случай, если API недоступен
    return ["60d3b41abdacab0026a733c6", "60d3b41abdacab0026a733c7"]

def get_invalid_ingredient_hash():
    """Возвращает невалидный хеш ингредиента."""
    return ["invalid_hash_123"]
from datetime import datetime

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
    # В реальном проекте эти данные можно хранить в переменных окружения
    return {
        "email": "existing_user@test.com",
        "password": "existing_password",
        "name": "Existing Name"
    }

def get_valid_ingredient_hashes():
    """Возвращает валидные хеши ингредиентов."""
    # В реальном проекте хеши можно получать через GET /api/ingredients
    return ["6043b41abdacab0626a733c6", "609646e4dc916e00276b2870"]

def get_invalid_ingredient_hash():
    """Возвращает невалидный хеш ингредиента."""
    return ["invalid_hash_123"]
import pytest
import requests
import allure
from helpers.user_data import (
    generate_unique_user,
    get_existing_user,
    get_valid_ingredient_hashes,
    get_invalid_ingredient_hash
)

BASE_URL = "https://stellarburgers.education-services.ru/api"

@pytest.fixture
def unique_user():
    """Фикстура для создания уникального пользователя."""
    return generate_unique_user()

@pytest.fixture
def existing_user():
    """Фикстура с данными существующего пользователя."""
    return get_existing_user()

@pytest.fixture
def auth_token(unique_user):
    """Фикстура для создания пользователя и получения токена авторизации."""
    with allure.step("Создание пользователя и получение токена"):
        response = requests.post(f"{BASE_URL}/auth/register", json=unique_user)
        assert response.status_code == 200, f"Не удалось создать пользователя: {response.text}"
        token = response.json().get("accessToken")
        yield token
        # Удаление пользователя после теста
        headers = {"Authorization": token}
        requests.delete(f"{BASE_URL}/auth/user", headers=headers)

@pytest.fixture
def valid_ingredient_hashes():
    """Фикстура с валидными хешами ингредиентов."""
    return get_valid_ingredient_hashes()

@pytest.fixture
def invalid_ingredient_hash():
    """Фикстура с невалидным хешем ингредиента."""
    return get_invalid_ingredient_hash()
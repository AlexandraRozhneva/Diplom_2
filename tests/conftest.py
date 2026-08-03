import sys
import os
import pytest
import requests
import allure

# Добавляем корневую директорию проекта в sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from helpers.data_generators import generate_user_data, get_ingredient_hashes, get_invalid_hash

BASE_URL = "https://stellarburgers.education-services.ru/api"

@pytest.fixture
def new_user_data():
    """Фикстура с данными для нового пользователя."""
    return generate_user_data()

@pytest.fixture
def registered_user(new_user_data):
    """Фикстура, которая регистрирует пользователя и возвращает его данные и токен."""
    with allure.step("Регистрация пользователя"):
        response = requests.post(f"{BASE_URL}/auth/register", json=new_user_data)
        assert response.status_code == 200, f"Не удалось создать пользователя: {response.text}"
        token = response.json().get("accessToken")
        yield {
            "user": new_user_data,
            "token": token
        }
        # Удаление пользователя после теста
        with allure.step("Удаление тестового пользователя"):
            try:
                headers = {"Authorization": token}
                requests.delete(f"{BASE_URL}/auth/user", headers=headers)
            except Exception as e:
                print(f"Не удалось удалить пользователя: {e}")

@pytest.fixture
def ingredient_hashes():
    """Фикстура с валидными хешами ингредиентов."""
    return get_ingredient_hashes()

@pytest.fixture
def invalid_ingredient_hash():
    """Фикстура с невалидным хешем."""
    return get_invalid_hash()
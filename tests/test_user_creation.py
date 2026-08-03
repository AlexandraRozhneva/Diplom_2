import pytest
import requests
import allure
from conftest import BASE_URL

@allure.epic("Пользователь")
@allure.story("Создание пользователя")
class TestUserCreation:

    @allure.title("Создание уникального пользователя")
    @allure.step("Отправка POST-запроса на /auth/register с уникальными данными")
    def test_create_unique_user(self, new_user_data):
        response = requests.post(f"{BASE_URL}/auth/register", json=new_user_data)
        
        with allure.step("Проверка успешного ответа (стр. 3-4 документации)"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["user"]["email"] == new_user_data["email"]
            assert response.json()["user"]["name"] == new_user_data["name"]
            assert "accessToken" in response.json()
            assert "refreshToken" in response.json()

    @allure.title("Создание пользователя, который уже зарегистрирован")
    @allure.step("Отправка POST-запроса на /auth/register с существующими данными")
    def test_create_existing_user(self, registered_user):
        existing_user_data = registered_user["user"]
        response = requests.post(f"{BASE_URL}/auth/register", json=existing_user_data)
        
        with allure.step("Проверка ответа с ошибкой (стр. 3 документации)"):
            assert response.status_code == 403
            assert response.json()["success"] is False
            assert response.json()["message"] == "User already exists"

    @allure.title("Создание пользователя без одного обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    @allure.step("Отправка POST-запроса на /auth/register без поля {missing_field}")
    def test_create_user_missing_field(self, new_user_data, missing_field):
        invalid_data = new_user_data.copy()
        invalid_data.pop(missing_field)
        response = requests.post(f"{BASE_URL}/auth/register", json=invalid_data)
        
        with allure.step("Проверка ответа с ошибкой (стр. 3 документации)"):
            assert response.status_code == 403
            assert response.json()["success"] is False
            assert response.json()["message"] == "Email, password and name are required fields"
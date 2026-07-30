import pytest
import requests
import allure
from conftest import BASE_URL

@allure.epic("Пользователь")
@allure.story("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, unique_user):
        with allure.step("Отправка запроса на регистрацию"):
            response = requests.post(f"{BASE_URL}/auth/register", json=unique_user)
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["user"]["email"] == unique_user["email"]
            assert response.json()["user"]["name"] == unique_user["name"]
            assert "accessToken" in response.json()

    @allure.title("Создание пользователя, который уже существует")
    def test_create_existing_user(self, existing_user):
        with allure.step("Отправка запроса на регистрацию существующего пользователя"):
            response = requests.post(f"{BASE_URL}/auth/register", json=existing_user)
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 403
            assert response.json()["message"] == "User already exists"

    @allure.title("Создание пользователя без одного обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field(self, unique_user, missing_field):
        with allure.step(f"Удаление поля '{missing_field}' из данных"):
            invalid_user = unique_user.copy()
            invalid_user.pop(missing_field)
        
        with allure.step("Отправка запроса на регистрацию"):
            response = requests.post(f"{BASE_URL}/auth/register", json=invalid_user)
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 403
            assert response.json()["message"] == "Email, password and name are required fields"
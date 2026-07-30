import requests
import allure
from conftest import BASE_URL

@allure.epic("Пользователь")
@allure.story("Логин пользователя")
class TestLoginUser:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, existing_user):
        login_data = {
            "email": existing_user["email"],
            "password": existing_user["password"]
        }
        with allure.step("Отправка запроса на логин"):
            response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["user"]["email"] == existing_user["email"]

    @allure.title("Вход с неверным логином")
    def test_login_invalid_email(self, existing_user):
        login_data = {
            "email": "wrong_email@test.com",
            "password": existing_user["password"]
        }
        with allure.step("Отправка запроса на логин с неверным email"):
            response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 401
            assert response.json()["message"] == "email or password are incorrect"

    @allure.title("Вход с неверным паролем")
    def test_login_invalid_password(self, existing_user):
        login_data = {
            "email": existing_user["email"],
            "password": "wrong_password"
        }
        with allure.step("Отправка запроса на логин с неверным паролем"):
            response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 401
            assert response.json()["message"] == "email or password are incorrect"
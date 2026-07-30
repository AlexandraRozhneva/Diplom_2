import pytest
import requests
import allure
from conftest import BASE_URL

@allure.epic("Заказы")
@allure.story("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth(self, auth_token, valid_ingredient_hashes):
        headers = {"Authorization": auth_token}
        order_data = {"ingredients": valid_ingredient_hashes}
        
        with allure.step("Отправка запроса на создание заказа (авторизован)"):
            response = requests.post(f"{BASE_URL}/orders", json=order_data, headers=headers)
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 200, \
                f"Ожидался 200, получен {response.status_code}. Ответ: {response.text}"
            assert response.json()["success"] is True
            assert "order" in response.json()
            assert "number" in response.json()["order"]

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self, valid_ingredient_hashes):
        order_data = {"ingredients": valid_ingredient_hashes}
        
        with allure.step("Отправка запроса на создание заказа без токена авторизации"):
            response = requests.post(f"{BASE_URL}/orders", json=order_data)
        
        with allure.step("Проверка ответа согласно документации"):
            # Согласно документации (стр. 5): только авторизованные пользователи могут делать заказы
            assert response.status_code == 401, \
                f"Ожидался статус 401, получен {response.status_code}. Ответ: {response.text}"
            assert response.json()["success"] is False
            assert response.json()["message"] == "You should be authorised"

    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, auth_token, valid_ingredient_hashes):
        headers = {"Authorization": auth_token}
        order_data = {"ingredients": valid_ingredient_hashes}
        
        with allure.step("Отправка запроса на создание заказа с ингредиентами"):
            response = requests.post(f"{BASE_URL}/orders", json=order_data, headers=headers)
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert "order" in response.json()
            assert "number" in response.json()["order"]

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, auth_token):
        headers = {"Authorization": auth_token}
        order_data = {"ingredients": []}
        
        with allure.step("Отправка запроса на создание заказа без ингредиентов"):
            response = requests.post(f"{BASE_URL}/orders", json=order_data, headers=headers)
        
        with allure.step("Проверка ответа"):
            assert response.status_code == 400
            assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_invalid_hash(self, auth_token, invalid_ingredient_hash):
        headers = {"Authorization": auth_token}
        order_data = {"ingredients": invalid_ingredient_hash}
        
        with allure.step("Отправка запроса с невалидным хешем"):
            response = requests.post(f"{BASE_URL}/orders", json=order_data, headers=headers)
        
        with allure.step("Проверка ответа (ожидается 500 Internal Server Error)"):
            assert response.status_code == 500
import requests
import allure
from conftest import BASE_URL

@allure.epic("Заказы")
class TestCreateOrder:

    @allure.title("Создание заказа без авторизации")
    def test_create_order_unauthorized(self):
        ingredients = requests.get(f"{BASE_URL}/ingredients").json()["data"]
        with allure.step("Отправляем POST-запрос без токена"):
            response = requests.post(f"{BASE_URL}/orders", json={"ingredients": [ingredients[0]["_id"]]})
        with allure.step(f"Ожидаем 401, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 401

    @allure.title("Создание заказа с валидными ингредиентами")
    def test_create_order_valid(self, auth_token):
        headers = {"Authorization": auth_token}
        ingredients = requests.get(f"{BASE_URL}/ingredients").json()["data"]
        with allure.step("Отправляем POST-запрос с валидными ингредиентами"):
            response = requests.post(f"{BASE_URL}/orders", json={"ingredients": [i["_id"] for i in ingredients[:3]]}, headers=headers)
        with allure.step(f"Ожидаем 200, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 200

    @allure.title("Создание заказа с невалидным ингредиентом")
    def test_create_order_invalid_ingredient(self, auth_token):
        headers = {"Authorization": auth_token}
        with allure.step("Отправляем POST-запрос с несуществующим ингредиентом"):
            response = requests.post(f"{BASE_URL}/orders", json={"ingredients": ["invalid_id"]}, headers=headers)
        with allure.step(f"Ожидаем 400, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 400

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_no_ingredients(self, auth_token):
        headers = {"Authorization": auth_token}
        with allure.step("Отправляем POST-запрос без ингредиентов"):
            response = requests.post(f"{BASE_URL}/orders", json={"ingredients": []}, headers=headers)
        with allure.step(f"Ожидаем 400, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 400

    @allure.title("Создание заказа с дублирующимися ингредиентами")
    def test_create_order_duplicate_ingredients(self, auth_token):
        headers = {"Authorization": auth_token}
        ingredients = requests.get(f"{BASE_URL}/ingredients").json()["data"]
        ids = [ingredients[0]["_id"], ingredients[0]["_id"]]
        with allure.step("Отправляем POST-запрос с дублирующимися ингредиентами"):
            response = requests.post(f"{BASE_URL}/orders", json={"ingredients": ids}, headers=headers)
        with allure.step(f"Ожидаем 200, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 200

    @allure.title("Создание заказа с максимальным количеством ингредиентов")
    def test_create_order_max_ingredients(self, auth_token):
        headers = {"Authorization": auth_token}
        ingredients = requests.get(f"{BASE_URL}/ingredients").json()["data"]
        ids = [i["_id"] for i in ingredients]
        with allure.step("Отправляем POST-запрос с всеми ингредиентами"):
            response = requests.post(f"{BASE_URL}/orders", json={"ingredients": ids}, headers=headers)
        with allure.step(f"Ожидаем 200, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 200

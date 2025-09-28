import requests
import allure
from conftest import BASE_URL

@allure.epic("Заказы")
class TestGetOrders:

    @allure.title("Получение списка заказов авторизированного пользователя")
    def test_get_orders_auth(self, auth_token):
        headers = {"Authorization": auth_token}
        with allure.step("Отправляем GET-запрос на список заказов"):
            response = requests.get(f"{BASE_URL}/orders", headers=headers)
        with allure.step(f"Ожидаем 200, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 200

    @allure.title("Получение списка заказов без авторизации")
    def test_get_orders_unauth(self):
        with allure.step("Отправляем GET-запрос на список заказов без токена"):
            response = requests.get(f"{BASE_URL}/orders")
        with allure.step(f"Ожидаем 401, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 401

    @allure.title("Получение конкретного заказа авторизованного пользователя")
    def test_get_single_order(self, auth_token):
        headers = {"Authorization": auth_token}
        orders = requests.get(f"{BASE_URL}/orders", headers=headers).json().get("orders", [])
        if orders:
            order_id = orders[0]["_id"]
            with allure.step("Отправляем GET-запрос на конкретный заказ"):
                response = requests.get(f"{BASE_URL}/orders/{order_id}", headers=headers)
            with allure.step(f"Ожидаем 200, пришло {response.status_code}, тело: {response.text}"):
                assert response.status_code == 200

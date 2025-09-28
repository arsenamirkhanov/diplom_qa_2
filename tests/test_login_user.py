import requests
import allure
from conftest import BASE_URL

@allure.epic("Пользователи")
class TestLoginUser:

    @allure.title("Авторизация с корректными данными")
    def test_login_user_success(self, user_data):
        requests.post(f"{BASE_URL}/auth/register", json=user_data)
        with allure.step("Отправляем POST-запрос на авторизацию"):
            response = requests.post(f"{BASE_URL}/auth/login", json={"email": user_data["email"], "password": user_data["password"]})
        with allure.step(f"Ожидаем 200, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 200

    @allure.title("Авторизация с неверным паролем")
    def test_login_user_wrong_password(self, user_data):
        requests.post(f"{BASE_URL}/auth/register", json=user_data)
        with allure.step("Отправляем POST-запрос с неверным паролем"):
            response = requests.post(f"{BASE_URL}/auth/login", json={"email": user_data["email"], "password": "wrong"})
        with allure.step(f"Ожидаем 401, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 401

    @allure.title("Авторизация с некорректным email")
    def test_login_user_invalid_email(self):
        with allure.step("Отправляем POST-запрос с некорректным email"):
            response = requests.post(f"{BASE_URL}/auth/login", json={"email": "invalidemail", "password": "password"})
        with allure.step(f"Ожидаем 401, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 401

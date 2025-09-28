import requests
import allure
from conftest import BASE_URL

@allure.epic("Пользователи")
class TestUpdateUser:

    @allure.title("Обновление имени пользователя")
    def test_update_user_name(self, auth_token):
        headers = {"Authorization": auth_token}
        new_data = {"name": "НовоеИмя"}
        with allure.step("Отправляем PATCH-запрос на изменение имени"):
            response = requests.patch(f"{BASE_URL}/auth/user", json=new_data, headers=headers)
        with allure.step(f"Ожидаем 200, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 200

    @allure.title("Попытка обновления с пустым именем")
    def test_update_user_empty_name(self, auth_token):
        headers = {"Authorization": auth_token}
        new_data = {"name": ""}
        with allure.step("Отправляем PATCH-запрос с пустым именем"):
            response = requests.patch(f"{BASE_URL}/auth/user", json=new_data, headers=headers)
        with allure.step(f"Ожидаем 403, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 403

    @allure.title("Попытка обновления email на уже существующий")
    def test_update_user_email_duplicate(self, auth_token, user_data):
        headers = {"Authorization": auth_token}
        # создаём второго пользователя
        new_user = {"name": "Another", "email": "another@example.com", "password": "password123"}
        requests.post(f"{BASE_URL}/auth/register", json=new_user)
        new_data = {"email": new_user["email"]}
        with allure.step("Отправляем PATCH-запрос с email уже существующего пользователя"):
            response = requests.patch(f"{BASE_URL}/auth/user", json=new_data, headers=headers)
        with allure.step(f"Ожидаем 403, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 403

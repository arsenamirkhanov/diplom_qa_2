import requests
import allure
from conftest import BASE_URL

@allure.epic("Пользователи")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, user_data):
        with allure.step("Отправляем POST-запрос на регистрацию пользователя"):
            response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
        with allure.step(f"Проверяем код ответа {response.status_code}"):
            assert response.status_code == 200
        with allure.step("Проверяем тело ответа"):
            body = response.json()
            assert body["success"] is True
            assert body["user"]["email"].lower() == user_data["email"].lower()

    @allure.title("Создание пользователя с существующим email")
    def test_create_existing_user(self, user_data):
        requests.post(f"{BASE_URL}/auth/register", json=user_data)
        with allure.step("Отправляем POST-запрос на регистрацию с тем же email"):
            response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
        with allure.step(f"Ожидаем 403, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 403

    @allure.title("Создание пользователя с коротким паролем")
    def test_create_user_short_password(self, user_data):
        user_data["password"] = "123"
        with allure.step("Отправляем POST-запрос с коротким паролем"):
            response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
        with allure.step(f"Ожидаем 403, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 403

    @allure.title("Создание пользователя с пустым именем")
    def test_create_user_empty_name(self, user_data):
        user_data["name"] = ""
        with allure.step("Отправляем POST-запрос с пустым именем"):
            response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
        with allure.step(f"Ожидаем 403, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 403

    @allure.title("Создание пользователя с некорректным email")
    def test_create_user_invalid_email(self, user_data):
        user_data["email"] = "invalidemail"
        with allure.step("Отправляем POST-запрос с некорректным email"):
            response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
        with allure.step(f"Ожидаем 403, пришло {response.status_code}, тело: {response.text}"):
            assert response.status_code == 403

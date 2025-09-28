import pytest

BASE_URL = "https://stellarburgers.nomoreparties.site/api"

@pytest.fixture
def user_data():
    import random, string
    name = "User_" + "".join(random.choices(string.ascii_letters, k=5))
    email = "test_" + "".join(random.choices(string.ascii_letters + string.digits, k=6)) + "@example.com"
    password = "".join(random.choices(string.ascii_letters + string.digits, k=8))
    return {"name": name, "email": email, "password": password}

@pytest.fixture
def auth_token(user_data):
    import requests
    response = requests.post(f"{BASE_URL}/auth/login", json={"email": user_data["email"], "password": user_data["password"]})
    if response.status_code == 200:
        return "Bearer " + response.json().get("accessToken", "")
    return None

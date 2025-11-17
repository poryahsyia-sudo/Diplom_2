import allure
from api.auth_api import AuthAPI
from conftest import create_user  # импорт фикстуры

@allure.feature("User Login")
class TestAuth:

    @allure.story("Авторизация существующего пользователя")
    @allure.title("Успешный вход под зарегистрированным пользователем")
    def test_login_existing_user(self, create_user):
        user = create_user["user"]
        response = AuthAPI.login_user({"email": user["email"], "password": user["password"]})
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.story("Авторизация с неверными данными")
    @allure.title("Попытка входа с неправильным email и паролем")
    def test_login_wrong_credentials(self):
        response = AuthAPI.login_user({"email": "wrong@mail.com", "password": "12345"})
        assert response.status_code == 401

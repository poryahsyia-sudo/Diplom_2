import allure
from api.auth_api import AuthAPI
from conftest import create_user  # импорт фикстуры

@allure.feature("User Login")
class TestAuth:

    @allure.story("Авторизация существующего пользователя")
    @allure.title("Успешный вход под зарегистрированным пользователем")
    def test_login_existing_user(self, create_user):
        user = create_user["user"]
        with allure.step("Отправка запроса авторизации с валидными данными"):
            response = AuthAPI.login_user({"email": user["email"], "password": user["password"]})

        with allure.step("Проверка статуса и тела ответа"):
            assert response.status_code == 200
            body = response.json()
            assert body.get("success") is True
            assert "accessToken" in body
            assert "refreshToken" in body

    @allure.story("Авторизация с неверными данными")
    @allure.title("Попытка входа с неправильным email и паролем")
    def test_login_wrong_credentials(self):
        with allure.step("Отправка запроса авторизации с неверными данными"):
            response = AuthAPI.login_user({"email": "wrong@mail.com", "password": "12345"})

        with allure.step("Проверка статуса и тела ответа"):
            assert response.status_code == 401
            body = response.json()
            assert body.get("success") is False
            assert "message" in body
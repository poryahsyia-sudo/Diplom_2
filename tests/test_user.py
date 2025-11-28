import pytest
import allure
from api.user_api import UserAPI
from utils.data_generator import generate_user

@allure.feature("User Registration")
class TestUser:

    @allure.story("Регистрация нового пользователя")
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self):
        data = generate_user()
        with allure.step("Отправка запроса регистрации уникального пользователя"):
            response = UserAPI.create_user(data)

        with allure.step("Проверка статуса и тела ответа"):
            assert response.status_code == 200
            body = response.json()
            assert body.get("success") is True
            assert "accessToken" in body

    @allure.story("Регистрация существующего пользователя")
    @allure.title("Попытка создать пользователя, который уже зарегистрирован")
    def test_create_existing_user(self):
        data = generate_user()
        UserAPI.create_user(data)
        with allure.step("Отправка повторного запроса регистрации того же пользователя"):
            response = UserAPI.create_user(data)

        with allure.step("Проверка статуса и тела ответа"):
            assert response.status_code == 403
            body = response.json()
            assert body.get("success") is False
            assert "message" in body

    @allure.story("Регистрация с пропущенным обязательным полем")
    @allure.title("Создание пользователя без email")
    def test_create_user_missing_field(self):
        data = generate_user()
        del data["email"]
        with allure.step("Отправка запроса регистрации без email"):
            response = UserAPI.create_user(data)

        with allure.step("Проверка статуса и тела ответа"):
            assert response.status_code == 403
            body = response.json()
            assert body.get("success") is False
            assert "message" in body
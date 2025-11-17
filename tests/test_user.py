import pytest
import allure
from api.user_api import UserAPI
from utils.data_generator import user_data

@allure.feature("User Registration")
class TestUser:

    @allure.story("Регистрация нового пользователя")
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self):
        data = user_data()
        response = UserAPI.create_user(data)
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.story("Регистрация существующего пользователя")
    @allure.title("Попытка создать пользователя, который уже зарегистрирован")
    def test_create_existing_user(self):
        data = user_data()
        UserAPI.create_user(data)
        response = UserAPI.create_user(data)
        assert response.status_code == 403

    @allure.story("Регистрация с пропущенным обязательным полем")
    @allure.title("Создание пользователя без email")
    def test_create_user_missing_field(self):
        data = user_data()
        del data["email"]
        response = UserAPI.create_user(data)
        assert response.status_code == 403

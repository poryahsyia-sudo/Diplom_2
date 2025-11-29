import allure
from api.base_api import BaseAPI
from urls import REGISTER_URL, USER_URL

class UserAPI(BaseAPI):

    @staticmethod
    @allure.step("Регистрация нового пользователя")
    def create_user(data):
        response = BaseAPI.post(REGISTER_URL, data=data)
        with allure.step("Проверка тела ответа регистрации"):
            body = response.json()
            if response.status_code == 200:
                assert body.get("success") is True
                assert "accessToken" in body
            elif response.status_code == 403:
                assert "message" in body
        return response

    @staticmethod
    @allure.step("Удаление пользователя")
    def delete_user(token):
        headers = {"Authorization": token}
        response = BaseAPI.delete(USER_URL, headers=headers)
        assert response.status_code in [200, 202, 204]
        return response

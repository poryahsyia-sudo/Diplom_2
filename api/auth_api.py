import allure
from api.base_api import BaseAPI
from urls import LOGIN_URL

class AuthAPI(BaseAPI):

    @staticmethod
    @allure.step("Авторизация пользователя")
    def login_user(data):
        response = BaseAPI.post(LOGIN_URL, data=data)
        with allure.step("Проверка тела ответа авторизации"):
            body = response.json()
            if response.status_code == 200:
                assert body.get("success") is True, f"Ожидался success=True, получено {body}"
                assert "accessToken" in body, "accessToken отсутствует в ответе"
            else:
                assert "message" in body, "Отсутствует сообщение об ошибке"
        return response

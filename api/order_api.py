import allure
from api.base_api import BaseAPI
from urls import ORDERS_URL

class OrderAPI(BaseAPI):

    @staticmethod
    @allure.step("Создание заказа")
    def create_order(data, token=None):
        headers = {"Authorization": token} if token else None
        response = BaseAPI.post(ORDERS_URL, data=data, headers=headers)
        with allure.step("Проверка тела ответа создания заказа"):
            body = response.json()
            if response.status_code == 200:
                assert body.get("success") is True
            elif response.status_code == 400:
                assert "message" in body
            elif response.status_code == 500:
                assert "message" in body or body.get("success") is False
        return response

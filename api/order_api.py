import requests
import allure
from urls import ORDERS_URL


class OrderAPI:

    @staticmethod
    @allure.step("Создание заказа")
    def create_order(data, token=None):
        headers = {"Authorization": token} if token else {}
        response = requests.post(ORDERS_URL, json=data, headers=headers)
        try:
            body = response.json()
        except ValueError:
            body = {"message": response.text, "success": False}
        allure.attach(
            str(body),
            name="Response body",
            attachment_type=allure.attachment_type.TEXT
        )
        return response

import allure
from api.order_api import OrderAPI
from conftest import create_user  # импорт фикстуры

@allure.feature("Order Creation")
class TestOrder:

    @allure.story("Создание заказа с авторизацией")
    @allure.title("Заказ с авторизацией пользователя")
    def test_create_order_with_auth(self, create_user):
        token = create_user["token"]
        order = {"ingredients": ["61c0c5a71d1f82001bdaaa6d"]}
        with allure.step("Отправка запроса создания заказа с авторизацией"):
            response = OrderAPI.create_order(order, token)

        with allure.step("Проверка статуса и тела ответа"):
            assert response.status_code == 200
            body = response.json()
            assert body.get("success") is True
            assert "order" in body

    @allure.story("Создание заказа с ингредиентами")
    @allure.title("Заказ с указанием ингредиентов")
    def test_create_order_with_ingredients(self, create_user):
        token = create_user["token"]
        order = {"ingredients": ["61c0c5a71d1f82001bdaaa6d", "61c0c5a71d1f82001bdaaa6f"]}
        with allure.step("Отправка запроса с несколькими ингредиентами"):
            response = OrderAPI.create_order(order, token)

        with allure.step("Проверка статуса и тела ответа"):
            assert response.status_code == 200
            body = response.json()
            assert body.get("success") is True
            assert "order" in body
            assert len(body["order"]["ingredients"]) == 2

    @allure.story("Создание заказа без авторизации")
    @allure.title("Заказ без авторизации")
    def test_create_order_without_auth(self):
        order = {"ingredients": ["61c0c5a71d1f82001bdaaa6d"]}
        with allure.step("Отправка запроса без токена"):
            response = OrderAPI.create_order(order)

        with allure.step("Проверка статуса и тела ответа"):
            assert response.status_code == 200
            body = response.json()
            assert body.get("success") is True
            assert "order" in body

    @allure.story("Создание заказа без ингредиентов")
    @allure.title("Попытка создать заказ без ингредиентов")
    def test_create_order_no_ingredients(self, create_user):
        token = create_user["token"]
        with allure.step("Отправка запроса без ингредиентов"):
            response = OrderAPI.create_order({"ingredients": []}, token)

        with allure.step("Проверка статуса и тела ответа"):
            assert response.status_code == 400
            body = response.json()
            assert body.get("success") is False
            assert "message" in body

    @allure.story("Создание заказа с неверным хешем ингредиентов")
    @allure.title("Попытка создать заказ с некорректным хешем ингредиентов")
    def test_create_order_wrong_ingredients(self, create_user):
        token = create_user["token"]
        with allure.step("Отправка запроса с некорректным хешем"):
            response = OrderAPI.create_order({"ingredients": ["wronghash"]}, token)

        with allure.step("Проверка статуса и тела ответа"):
            assert response.status_code == 500
            body = response.json()
            assert body.get("success") is False
            assert "message" in body
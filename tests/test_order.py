import allure
from api.user_api import UserAPI
from api.auth_api import AuthAPI
from api.order_api import OrderAPI
from utils.data_generator import user_data

@allure.feature("Order Creation")
class TestOrder:

    @allure.story("Создание заказа с авторизацией")
    @allure.title("Заказ с авторизацией пользователя")
    def test_create_order_with_auth(self):
        user = user_data()
        UserAPI.create_user(user)
        token = AuthAPI.login_user({"email": user["email"], "password": user["password"]}).json()["accessToken"]
        order = {"ingredients": ["61c0c5a71d1f82001bdaaa6d"]}
        response = OrderAPI.create_order(order, token)
        assert response.status_code == 200

    @allure.story("Создание заказа без авторизации")
    @allure.title("Заказ без авторизации")
    def test_create_order_without_auth(self):
        order = {"ingredients": ["61c0c5a71d1f82001bdaaa6d"]}
        response = OrderAPI.create_order(order)
        assert response.status_code == 200

    @allure.story("Создание заказа с ингредиентами")
    @allure.title("Заказ с указанием ингредиентов")
    def test_create_order_with_ingredients(self):
        user = user_data()
        UserAPI.create_user(user)
        token = AuthAPI.login_user({"email": user["email"], "password": user["password"]}).json()["accessToken"]
        order = {"ingredients": ["61c0c5a71d1f82001bdaaa6d", "61c0c5a71d1f82001bdaaa6f"]}
        response = OrderAPI.create_order(order, token)
        assert response.status_code == 200
        assert len(response.json()["order"]["ingredients"]) == 2
        
    @allure.story("Создание заказа без ингредиентов")
    @allure.title("Попытка создать заказ без ингредиентов")
    def test_create_order_no_ingredients(self):
        user = user_data()
        UserAPI.create_user(user)
        token = AuthAPI.login_user({"email": user["email"], "password": user["password"]}).json()["accessToken"]
        response = OrderAPI.create_order({"ingredients": []}, token)
        assert response.status_code == 400

    @allure.story("Создание заказа с неверным хешем ингредиентов")
    @allure.title("Попытка создать заказ с некорректным хешем ингредиентов")
    def test_create_order_wrong_ingredients(self):
        user = user_data()
        UserAPI.create_user(user)
        token = AuthAPI.login_user({"email": user["email"], "password": user["password"]}).json()["accessToken"]
        response = OrderAPI.create_order({"ingredients": ["wronghash"]}, token)
        assert response.status_code == 500

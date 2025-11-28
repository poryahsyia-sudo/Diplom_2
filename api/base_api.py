import allure
import requests

class BaseAPI:
    @staticmethod
    @allure.step("POST-запрос к API")
    def post(url, data=None, headers=None):
        response = requests.post(url, json=data, headers=headers)
        return response

    @staticmethod
    @allure.step("GET-запрос к API")
    def get(url, headers=None):
        response = requests.get(url, headers=headers)
        return response

    @staticmethod
    @allure.step("DELETE-запрос к API")
    def delete(url, headers=None):
        response = requests.delete(url, headers=headers)
        return response

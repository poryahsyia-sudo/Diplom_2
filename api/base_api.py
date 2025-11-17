import requests

class BaseAPI:
    BASE_URL = "https://stellarburgers.education-services.ru/api"

    @staticmethod
    def post(endpoint, data=None, headers=None):
        return requests.post(f"{BaseAPI.BASE_URL}{endpoint}", json=data, headers=headers)

    @staticmethod
    def get(endpoint, headers=None):
        return requests.get(f"{BaseAPI.BASE_URL}{endpoint}", headers=headers)

    @staticmethod
    def delete(endpoint, headers=None):
        return requests.delete(f"{BaseAPI.BASE_URL}{endpoint}", headers=headers)

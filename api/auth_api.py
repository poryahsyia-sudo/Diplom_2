from .base_api import BaseAPI

class AuthAPI(BaseAPI):

    @staticmethod
    def login_user(data):
        return BaseAPI.post("/auth/login", data=data)

from .base_api import BaseAPI

class UserAPI(BaseAPI):

    @staticmethod
    def create_user(data):
        return BaseAPI.post("/auth/register", data=data)

    @staticmethod
    def delete_user(token):
        headers = {"Authorization": token}
        return BaseAPI.delete("/auth/user", headers=headers)

from .base_api import BaseAPI

class OrderAPI(BaseAPI):

    @staticmethod
    def create_order(data, token=None):
        headers = {"Authorization": token} if token else None
        return BaseAPI.post("/orders", data=data, headers=headers)

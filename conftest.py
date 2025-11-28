import pytest
from api.user_api import UserAPI
from api.auth_api import AuthAPI
from utils.data_generator import generate_user

@pytest.fixture
def create_user():
    user = generate_user()
    UserAPI.create_user(user)
    token = AuthAPI.login_user({"email": user["email"], "password": user["password"]}).json()["accessToken"]
    yield {"user": user, "token": token}
    UserAPI.delete_user(token)

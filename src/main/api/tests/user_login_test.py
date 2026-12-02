import requests
import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.login_user_request import LoginUserRequest


@pytest.mark.api
class TestUserLogin:
    def test_login_admin(self, api_manager: ApiManager):
        login_admin_request = LoginUserRequest(username="admin", password="123456")
        response = api_manager.admin_steps.login_user(login_admin_request)
        assert login_admin_request.username == response.user.username, "авторизация произошла не от username админа"
        assert response.user.role == "ROLE_ADMIN", "Роль авторизуемого пользователя не админская"

    def test_login_user(self, api_manager, create_user_request):
        response = api_manager.admin_steps.login_user(create_user_request)

        assert create_user_request.username == response.user.username, "авторизация произошла не от username пользователя"
        assert response.user.role == "ROLE_USER", "Роль авторизуемого пользователя не user"

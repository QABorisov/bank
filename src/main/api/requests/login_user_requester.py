import requests

from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse
from src.main.api.requests.requester import Requester
from requests import Response


class LoginUserRequester(Requester):
    def post(self, login_user_request: LoginUserRequest) -> LoginUserResponse | Response:
        self.url = f"{self.base_url}/auth/token/login"
        response = requests.post(
            url=self.url,
            headers=self.headers,
            json=login_user_request.model_dump()
        )
        self.response_spec(response)
        return LoginUserResponse(**response.json())

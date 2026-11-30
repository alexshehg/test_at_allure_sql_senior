from requests import Response

from module5_API.senior.models.login_user_request import LoginUserRequest
from module5_API.senior.models.login_user_response import LoginUserResponse
from module5_API.senior.requests.requester import Requester
import requests


class LoginUserRequester(Requester):
    def post(self, login_user_request: LoginUserRequest) -> LoginUserResponse | Response:
        url= f"{self.base_url}/auth/token/login"
        response = requests.post(
            url=url,
            json= login_user_request.model_dump(),
            headers=self.headers
        )
        self.response_spec(response)
        return LoginUserResponse(**response.json())


import requests
from http import HTTPStatus

from module5_API.senior.models.deposit_account_request import DepositAccountRequest
from module5_API.senior.models.deposit_account_response import DepositAccountResponse
from module5_API.senior.requests.requester import Requester


class DepositAccountRequester(Requester):
    def post(self, deposit_account_request: DepositAccountRequest):
        url=f"{self.base_url}/account/deposit"
        response = requests.post(
            url=url,
            json=deposit_account_request.model_dump(),
            headers=self.headers,
        )
        self.response_spec(response)
        if response.status_code in [HTTPStatus.OK, HTTPStatus.CREATED]:
            return DepositAccountResponse(**response.json())
        return response

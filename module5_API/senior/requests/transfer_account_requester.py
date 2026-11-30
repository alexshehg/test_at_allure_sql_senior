import requests
from http import HTTPStatus

from module5_API.senior.models import transfer_account_request
from module5_API.senior.models.transfer_account_response import TransferAccountResponse
from module5_API.senior.requests.requester import Requester


class TransferAccountRequester(Requester):
    def post(self, transfer_account_request: TransferAccountRequest):
        url=f"{self.base_url}/account/transfer"
        response = requests.post(
            url=url,
            json=transfer_account_request.model_dump(),
            headers=self.headers,
        )
        self.response_spec(response)
        if response.status_code in [HTTPStatus.OK, HTTPStatus.CREATED]:
            return TransferAccountResponse(**response.json())
        return response

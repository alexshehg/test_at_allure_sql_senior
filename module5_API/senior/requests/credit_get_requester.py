import requests
from http import HTTPStatus

from module5_API.senior.models.credit_get_request import CreditGetRequest
from module5_API.senior.models.credit_get_response import CreditGetResponse
from module5_API.senior.requests.requester import Requester


class CreditGetRequester(Requester):
    def post(self, credit_get_request: CreditGetRequest):
        url=f"{self.base_url}/credit/request"
        response = requests.post(
            url=url,
            json=credit_get_request.model_dump(),
            headers=self.headers,
        )
        self.response_spec(response)
        if response.status_code in [HTTPStatus.OK, HTTPStatus.CREATED]:
            return CreditGetResponse(**response.json())
        return response

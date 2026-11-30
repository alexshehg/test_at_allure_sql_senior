from module5_API.senior.configs.config import Config
from module5_API.senior.foundation.http_requester import HttpRequester
from module5_API.senior.foundation.requesters.crud_requester import CrudRequester
from module5_API.senior.models.base_model import BaseModel
from module5_API.senior.specs import response_specs
from typing import Optional
import allure

class ValidateCrudRequester(HttpRequester):
    def __init__(self, request_spec, endpoint, response_spec):
        super().__init__(request_spec, endpoint, response_spec)
        self.crud_requester = CrudRequester(
            request_spec= request_spec,
            endpoint= endpoint,
            response_spec = response_spec
        )

    def post(self, model: Optional[BaseModel] = None) -> Optional[BaseModel]:
        response = self.crud_requester.post(model)

        with allure.step(f"POST {Config.fetch("backendUrl")}{self.endpoint.value.url} and Validated model"):
            allure.attach(f"Validated Model Response: {self.endpoint.value.response_model.__name__}")

        self.response_spec(response)
        return self.endpoint.value.response_model.model_validate(response.json())

    def delete(self, user_id: int):
        response = self.crud_requester.delete(user_id)
        self.response_spec(response)
        return self.endpoint.value.response_model.model_validate(response.json())
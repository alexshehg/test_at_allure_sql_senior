from module5_API.senior.foundation.endpoint import Endpoint
from module5_API.senior.foundation.requesters.crud_requester import CrudRequester
from module5_API.senior.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from module5_API.senior.models import login_user_request
from module5_API.senior.models.create_user_request import CreateUserRequest
from module5_API.senior.models.login_user_request import LoginUserRequest
from module5_API.senior.steps.base_steps import BaseSteps
from module5_API.senior.specs.request_specs import RequestSpecs
from module5_API.senior.specs.response_specs import ResponseSpecs


class AdminSteps(BaseSteps):
    def create_user(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username="admin", password="123456"),
            Endpoint.ADMIN_CREATE_USER,
            ResponseSpecs.request_ok()
        ).post(create_user_request)

        self.created_obj.append(response)
        return response

    def delete_user(self, user_id: int):
        CrudRequester(
            RequestSpecs.auth_headers(username="admin", password="123456"),
            Endpoint.ADMIN_DELETE_USER,
            ResponseSpecs.request_ok()
        ).delete(user_id)

    def create_invalid_user(self, create_user_request: CreateUserRequest):
        CrudRequester(
            RequestSpecs.auth_headers(username="admin", password="123456"),
            Endpoint.ADMIN_CREATE_USER,
            ResponseSpecs.request_bad()
        ).post(create_user_request)


    def login_user(self, login_user_request: LoginUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.unauth_headers(),
            Endpoint.LOGIN_USER,
            ResponseSpecs.request_ok()
        ).post(login_user_request)
        return response
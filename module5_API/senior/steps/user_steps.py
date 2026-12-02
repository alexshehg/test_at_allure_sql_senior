from urllib import response
from module5_API.senior.foundation.endpoint import Endpoint
from module5_API.senior.foundation.requesters.crud_requester import CrudRequester

from module5_API.senior.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from module5_API.senior.models.create_user_request import CreateUserRequest
from module5_API.senior.models.credit_get_request import CreditGetRequest
from module5_API.senior.models.credit_repay_request import CreditRepayRequest
from module5_API.senior.models.deposit_account_request import DepositAccountRequest
from module5_API.senior.models.transfer_account_request import TransferAccountRequest
from module5_API.senior.specs.request_specs import RequestSpecs
from module5_API.senior.specs.response_specs import ResponseSpecs
from module5_API.senior.steps.base_steps import BaseSteps


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response

    def deposit_account(self, create_user_request: CreateUserRequest, deposit_account_request: DepositAccountRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(deposit_account_request)
        return response

    def deposit_account_invalid(self, create_user_request: CreateUserRequest, deposit_account_request: DepositAccountRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_bad()
        ).post(deposit_account_request)
        return response

    def transfer_account(self, create_user_request: CreateUserRequest, transfer_account_request: TransferAccountRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.TRANSFER_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(transfer_account_request)
        return response

    def transfer_account_invalid(self, create_user_request: CreateUserRequest, transfer_account_request: TransferAccountRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.TRANSFER_ACCOUNT,
            ResponseSpecs.request_bad()
        ).post(transfer_account_request)
        return response

    def credit_account(self, create_user_request: CreateUserRequest, credit_account_request: CreditGetRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREDIT_ACCOUNT,
            ResponseSpecs.request_created()
        ).post(credit_account_request)
        return response

    def credit_account_invalid(self, create_user_request: CreateUserRequest, credit_account_request: CreditGetRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREDIT_ACCOUNT,
            ResponseSpecs.request_forbidden()
        ).post(credit_account_request)
        return response

    def repay_credit(self, create_user_request: CreateUserRequest, credit_repay_request: CreditRepayRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.REPAY_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(credit_repay_request)
        return response

    def repay_credit_invalid(self, create_user_request: CreateUserRequest, credit_repay_request: CreditRepayRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.REPAY_ACCOUNT,
            ResponseSpecs.request_conflict()
        ).post(credit_repay_request)
        return response
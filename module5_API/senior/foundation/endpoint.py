from module5_API.senior.models.base_model import BaseModel
from typing import Optional, Type
from dataclasses import dataclass
from enum import Enum

from module5_API.senior.models.create_account_response import CreateAccountResponse
from module5_API.senior.models.create_user_request import CreateUserRequest
from module5_API.senior.models.create_user_response import CreateUserResponse
from module5_API.senior.models.credit_get_request import CreditGetRequest
from module5_API.senior.models.credit_get_response import CreditGetResponse
from module5_API.senior.models.credit_repay_request import CreditRepayRequest
from module5_API.senior.models.credit_repay_response import CreditRepayResponse
from module5_API.senior.models.deposit_account_request import DepositAccountRequest
from module5_API.senior.models.deposit_account_response import DepositAccountResponse
from module5_API.senior.models.login_user_request import LoginUserRequest
from module5_API.senior.models.login_user_response import LoginUserResponse
from module5_API.senior.models.transfer_account_request import TransferAccountRequest
from module5_API.senior.models.transfer_account_response import TransferAccountResponse


@dataclass
class EndpointConfiguration:
    url: str
    request_model: Optional[Type[BaseModel]]
    response_model: Optional[Type[BaseModel]]

class Endpoint(Enum):
    ADMIN_CREATE_USER = EndpointConfiguration(
        request_model = CreateUserRequest,
        url="/admin/create",
        response_model = CreateUserResponse
    )

    ADMIN_DELETE_USER = EndpointConfiguration(
        request_model = None,
        url = "/admin/users",
        response_model = None
    )

    LOGIN_USER = EndpointConfiguration(
        request_model = LoginUserRequest,
        url = "/auth/token/login",
        response_model = LoginUserResponse
    )

    CREATE_ACCOUNT = EndpointConfiguration(
        request_model = None,
        url = "/account/create",
        response_model = CreateAccountResponse
    )

    DEPOSIT_ACCOUNT = EndpointConfiguration(
        request_model = DepositAccountRequest,
        url = "/account/deposit",
        response_model = DepositAccountResponse
    )

    TRANSFER_ACCOUNT = EndpointConfiguration(
        request_model = TransferAccountRequest,
        url = "/account/transfer",
        response_model = TransferAccountResponse
    )

    CREDIT_ACCOUNT = EndpointConfiguration(
        request_model = CreditGetRequest,
        url = "/credit/request",
        response_model = CreditGetResponse
    )

    REPAY_ACCOUNT = EndpointConfiguration(
        request_model = CreditRepayRequest,
        url = "/credit/repay",
        response_model = CreditRepayResponse
    )
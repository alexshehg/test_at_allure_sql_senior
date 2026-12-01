import pytest

from module5_API.senior.models.create_user_request import CreateUserRequest
from module5_API.senior.generators.model_generator import RandomModelGenerator
from module5_API.senior.models.credit_get_request import CreditGetRequest
from module5_API.senior.models.credit_repay_request import CreditRepayRequest
from module5_API.senior.models.deposit_account_request import DepositAccountRequest

from module5_API.senior.generators.model_generator import RandomModelGenerator



@pytest.fixture
def create_user_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def create_account(api_manager, create_user_request, amount_for_deposit_valid):
    account = api_manager.user_steps.create_account(create_user_request)
    return account

@pytest.fixture
def create_two_deposit_accounts(api_manager, create_user_request, amount_for_deposit_valid):
    account_1 = api_manager.user_steps.create_account(create_user_request)
    account_2 = api_manager.user_steps.create_account(create_user_request)

    deposit_1 = DepositAccountRequest(accountId=account_1.id, amount=amount_for_deposit_valid)
    api_manager.user_steps.deposit_account(create_user_request, deposit_1)

    deposit_2 = DepositAccountRequest(accountId=account_2.id, amount=amount_for_deposit_valid)
    api_manager.user_steps.deposit_account(create_user_request, deposit_2)

    return account_1, account_2

@pytest.fixture
def create_user_for_credit(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)

    user_request.role = "ROLE_CREDIT_SECRET"

    api_manager.admin_steps.create_user(user_request)

    return user_request

@pytest.fixture
def create_account_for_credit(api_manager, create_user_for_credit):
    return api_manager.user_steps.create_account(create_user_for_credit)

@pytest.fixture
def create_user_with_credit(api_manager, create_account_for_credit, create_user_for_credit):
    return create_user_for_credit, create_account_for_credit

@pytest.fixture
def create_credit_for_repay_valid(api_manager, create_user_for_credit, create_account_for_credit, amount_for_credit_valid):
    credit_get_request = CreditGetRequest(accountId=create_account_for_credit.id, amount=amount_for_credit_valid, termMonths=12)

    return api_manager.user_steps.credit_account(create_user_for_credit, credit_get_request)

@pytest.fixture
def create_credit_for_repay_invalid(api_manager, create_user_for_credit, create_account_for_credit, amount_for_credit_valid_min):
    credit_get_request = CreditGetRequest(accountId=create_account_for_credit.id, amount=amount_for_credit_valid_min, termMonths=12)

    return api_manager.user_steps.credit_account(create_user_for_credit, credit_get_request)

@pytest.fixture
def repay_credit_invalid(api_manager, create_user_for_credit, create_account_for_credit, create_credit_for_repay_invalid, amount_for_credit_valid_min):
    repay_credit_request = CreditRepayRequest(creditId=create_credit_for_repay_invalid.creditId, accountId=create_account_for_credit.id, amount=amount_for_credit_valid_min)

    return api_manager.user_steps.repay_credit(create_user_for_credit, repay_credit_request)

@pytest.fixture
def deposit_account_request(api_manager, create_user_for_credit, create_account_for_credit, amount_for_deposit_valid_max):
    deposit_account_request = DepositAccountRequest(accountId=create_account_for_credit.id, amount=amount_for_deposit_valid_max)

    return api_manager.user_steps.deposit_account(create_user_for_credit, deposit_account_request)

@pytest.fixture
def repay_credit_valid(api_manager, create_user_for_credit, create_account_for_credit, create_credit_for_repay_valid, amount_for_credit_valid):
    repay_credit_request = CreditRepayRequest(creditId=create_credit_for_repay_valid.creditId, accountId=create_account_for_credit.id, amount=amount_for_credit_valid)

    return api_manager.user_steps.repay_credit(create_user_for_credit, repay_credit_request)
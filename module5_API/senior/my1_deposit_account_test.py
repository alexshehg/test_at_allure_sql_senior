from urllib import response

from module5_API.senior.db.crud.account_crud import AccountCrudDb as Account
from sqlalchemy.orm import Session
import requests
import pytest
from module5_API.senior.classes.api_manager import ApiManager
from module5_API.senior.models.create_user_request import CreateUserRequest
from module5_API.senior.models.deposit_account_request import DepositAccountRequest

@pytest.mark.api
class TestCreateAccount:
    def test_deposit_account_valid(self, db_session: Session, api_manager: ApiManager, amount_for_deposit_valid, create_user_request: CreateUserRequest):
        account = api_manager.user_steps.create_account(create_user_request)


        deposit_account_request = DepositAccountRequest(accountId=account.id, amount=amount_for_deposit_valid)

        response = api_manager.user_steps.deposit_account(create_user_request, deposit_account_request)

        assert response.balance == amount_for_deposit_valid, 'Баланс не соответсвует депозиту'

        account_from_db = Account.get_account_by_id(db_session, response.id)
        assert account_from_db.id == response.id, 'Аккаунт не создан, id аккаунта нет в БД'
        assert account_from_db.balance == response.balance, 'Баланс не соответсвует ожидаемому'

    def test_deposit_account_invalid(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest, amount_for_deposit_invalid_min, amount_for_deposit_invalid_max):
        account = api_manager.user_steps.create_account(create_user_request)

        deposit_account_request_1 = DepositAccountRequest(accountId=account.id, amount=amount_for_deposit_invalid_min)

        response_1 = api_manager.user_steps.deposit_account_invalid(create_user_request, deposit_account_request_1)

        assert response_1.json()["error"] == "Amount must be between 1000 and 9000"

        account_from_db = Account.get_account_by_id(db_session, account.id)
        assert account_from_db.balance == 0, 'Баланс не соответсвует ожидаемому'


        deposit_account_request_2= DepositAccountRequest(accountId=account.id, amount=amount_for_deposit_invalid_max)

        response_2 = api_manager.user_steps.deposit_account_invalid(create_user_request, deposit_account_request_2)

        assert response_2.json()["error"] == "Amount must be between 1000 and 9000"

        account_from_db = Account.get_account_by_id(db_session, account.id)
        assert account_from_db.balance == 0, 'Баланс не соответсвует ожидаемому'
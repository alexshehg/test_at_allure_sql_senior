from urllib import response

from module5_API.senior.db.crud.credit_crud import CreditCrudDb as Credit
from module5_API.senior.db.crud.account_crud import AccountCrudDb as Account
from sqlalchemy.orm import Session
import pytest
from module5_API.senior.classes.api_manager import ApiManager
from module5_API.senior.models.create_account_response import CreateAccountResponse
from module5_API.senior.models.create_user_request import CreateUserRequest
from module5_API.senior.models.credit_get_request import CreditGetRequest
from module5_API.senior.models.credit_repay_request import CreditRepayRequest
from module5_API.senior.models.deposit_account_request import DepositAccountRequest


@pytest.mark.api
class TestCreateAccount:
    def test_repay_credit_valid(self, api_manager: ApiManager, db_session: Session, create_user_for_credit: CreateUserRequest, create_account_for_credit: CreateAccountResponse, create_credit_for_repay_valid: CreditGetRequest, amount_for_credit_valid):
        repay_credit_request = CreditRepayRequest(creditId=create_credit_for_repay_valid.creditId, accountId=create_account_for_credit.id, amount=amount_for_credit_valid)

        response = api_manager.user_steps.repay_credit(create_user_for_credit, repay_credit_request)

        assert response.amountDeposited == amount_for_credit_valid

        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)
        assert credit_from_db.balance == 0, 'Кредит не погашен'

    def test_repay_credit_invalid(self, api_manager: ApiManager, db_session: Session, create_user_for_credit: CreateUserRequest, create_account_for_credit: CreateAccountResponse, create_credit_for_repay_invalid: CreditGetRequest, repay_credit_invalid: CreditRepayRequest, deposit_account_request: DepositAccountRequest, amount_for_credit_valid_min, amount_for_deposit_valid_max):
        account_from_db = Account.get_account_by_id(db_session, create_account_for_credit.id)
        assert account_from_db.balance == amount_for_deposit_valid_max, 'Баланс аккаунта - не соответствует ожидаемому ДО повторного погашения'

        repay_credit_request = CreditRepayRequest(creditId=create_credit_for_repay_invalid.creditId, accountId=create_account_for_credit.id, amount=amount_for_credit_valid_min)

        response = api_manager.user_steps.repay_credit_invalid(create_user_for_credit, repay_credit_request)
        assert response.json()['error'] == "The credit has already been repaid"

        credit_from_db = Credit.get_credit_by_id(db_session, create_credit_for_repay_invalid.creditId)
        assert credit_from_db.balance == 0, 'Кредит не погашен'

        db_session.refresh(account_from_db)

        account_from_db = Account.get_account_by_id(db_session, create_account_for_credit.id)
        assert account_from_db.balance == amount_for_credit_valid_min, 'Баланс аккаунта - не соответствует ожидаемому ДО повтрорного погашения'





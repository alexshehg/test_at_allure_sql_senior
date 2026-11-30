from module5_API.senior.classes.api_manager import ApiManager
from module5_API.senior.db.crud.credit_crud import CreditCrudDb as Credit
from module5_API.senior.db.crud.account_crud import AccountCrudDb as Account
from sqlalchemy.orm import Session
import pytest

from module5_API.senior.fixtures.db_fixture import db_session
from module5_API.senior.models.create_account_response import CreateAccountResponse
from module5_API.senior.models.create_user_request import CreateUserRequest
from module5_API.senior.models.credit_get_request import CreditGetRequest

@pytest.mark.api
class TestCreateAccount:
    def test_get_credit_valid(self, db_session: Session, api_manager: ApiManager, create_user_for_credit: CreateUserRequest, create_account_for_credit: CreateAccountResponse, amount_for_credit_valid):
        credit_get_request = CreditGetRequest(accountId=create_account_for_credit.id, amount=amount_for_credit_valid, termMonths=12)

        response = api_manager.user_steps.credit_account(create_user_for_credit, credit_get_request)
        assert response.balance == amount_for_credit_valid

        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)
        assert credit_from_db.id == response.creditId, 'Кредит не создан - ошибка'
        assert credit_from_db.balance == -amount_for_credit_valid, 'Баланс кредита - не соответсвует ожидаемому'

        account_from_db = Account.get_account_by_id(db_session, create_account_for_credit.id)
        assert account_from_db.balance == amount_for_credit_valid, 'Баланс аккаунта - не соответствует ожидаемому'

    def test_get_credit_invalid(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest, create_account_for_credit: CreateAccountResponse, amount_for_credit_valid):
        credit_get_request = CreditGetRequest(accountId=create_account_for_credit.id, amount=amount_for_credit_valid, termMonths=12)

        response = api_manager.user_steps.credit_account_invalid(create_user_request, credit_get_request)

        assert response.json()["detail"] == "Forbidden: ROLE_CREDIT access required"

        credit_from_db = Credit.get_credit_by_account_id(db_session, create_account_for_credit.id)
        assert credit_from_db is None, 'Кредит создан - ошибка'


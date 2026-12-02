import pytest
from module5_API.senior.classes.api_manager import ApiManager
from module5_API.senior.models.create_account_response import CreateAccountResponse
from module5_API.senior.models.create_user_request import CreateUserRequest
from module5_API.senior.models.transfer_account_request import TransferAccountRequest
from module5_API.senior.db.crud.account_crud import AccountCrudDb as Account
from sqlalchemy.orm import Session
from module5_API.senior.utility.test_data import Calculation

@pytest.mark.api
class TestCreateAccount:
    def test_transfer_on_second_account_valid(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest, create_two_deposit_accounts: CreateAccountResponse, amount_for_transfer_simple):
        account_first, account_second = create_two_deposit_accounts

        account_first_from_db = Account.get_account_by_id(db_session, account_first.id)
        account_second_from_db = Account.get_account_by_id(db_session, account_second.id)

        balance_account_first = account_first_from_db.balance
        balance_account_second = account_second_from_db.balance

        transfer_account_request = TransferAccountRequest(
            fromAccountId=account_first.id,
            toAccountId=account_second.id,
            amount=amount_for_transfer_simple
        )

        response = api_manager.user_steps.transfer_account(create_user_request, transfer_account_request)
        assert response.fromAccountIdBalance == pytest.approx(
    Calculation.sub_transfer(balance_account_first, amount_for_transfer_simple)
), 'Баланс пользователя, который отправлял денежные средства - не соответсвует ожидаемому'

        db_session.refresh(account_first_from_db)
        db_session.refresh(account_second_from_db)

        account_first_from_db = Account.get_account_by_id(db_session, account_first.id)
        account_second_from_db = Account.get_account_by_id(db_session, account_second.id)

        assert account_first_from_db.balance == pytest.approx(
    Calculation.sub_transfer(balance_account_first, amount_for_transfer_simple)
), 'Баланс отправляющего не соответсвует ожидаемому'
        assert account_second_from_db.balance == pytest.approx(
    Calculation.sum_transfer(balance_account_second, amount_for_transfer_simple)
), 'Баланс получающего не соответсвует ожидаемому'

    def test_transfer_on_second_account_invalid(self, db_session:Session, api_manager: ApiManager, create_user_request: CreateUserRequest, create_two_deposit_accounts: CreateAccountResponse):
        account_first, account_second = create_two_deposit_accounts

        account_first_from_db = Account.get_account_by_id(db_session, account_first.id)
        account_second_from_db = Account.get_account_by_id(db_session, account_second.id)

        balance_account_first = account_first_from_db.balance
        balance_account_second = account_second_from_db.balance

        transfer_account_request = TransferAccountRequest(
            fromAccountId=account_first.id,
            toAccountId=account_second.id,
            amount=499
        )

        response = api_manager.user_steps.transfer_account_invalid(create_user_request, transfer_account_request)

        assert response.json()["error"] == "Amount must be between 500 and 10000"

        account_from_db_1 = Account.get_account_by_id(db_session, account_first.id)
        account_from_db_2 = Account.get_account_by_id(db_session, account_second.id)

        assert account_from_db_1.balance == balance_account_first, 'Баланс не соответсвует ожидаемому'
        assert account_from_db_2.balance == balance_account_second, 'Баланс не соответсвует ожидаемому'
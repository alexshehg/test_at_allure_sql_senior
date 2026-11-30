import pytest
from module5_API.senior.classes.api_manager import ApiManager
from module5_API.senior.models.create_account_response import CreateAccountResponse
from module5_API.senior.models.create_user_request import CreateUserRequest
from module5_API.senior.models.transfer_account_request import TransferAccountRequest
from module5_API.senior.db.crud.account_crud import AccountCrudDb as Account
from sqlalchemy.orm import Session

@pytest.mark.api
class TestCreateAccount:
    def test_transfer_on_second_account_valid(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest, create_two_deposit_accounts: CreateAccountResponse, amount_for_transfer_simple):
        account_1, account_2 = create_two_deposit_accounts

        account_from_db_1 = Account.get_account_by_id(db_session, account_1.id)
        account_from_db_2 = Account.get_account_by_id(db_session, account_2.id)

        balance_1 = account_from_db_1.balance
        balance_2 = account_from_db_2.balance

        transfer_account_request = TransferAccountRequest(
            fromAccountId=account_1.id,
            toAccountId=account_2.id,
            amount=amount_for_transfer_simple
        )

        response = api_manager.user_steps.transfer_account(create_user_request, transfer_account_request)
        assert response.fromAccountIdBalance == pytest.approx(balance_1 - amount_for_transfer_simple), 'Баланс пользователя, который отправлял денежные средства - не соответсвует ожидаемому'

        db_session.refresh(account_from_db_1)
        db_session.refresh(account_from_db_2)

        account_from_db_1 = Account.get_account_by_id(db_session, account_1.id)
        account_from_db_2 = Account.get_account_by_id(db_session, account_2.id)

        assert account_from_db_1.balance == pytest.approx(balance_1 - amount_for_transfer_simple), 'Баланс отправляющего не соответсвует ожидаемому'
        assert account_from_db_2.balance == pytest.approx(balance_2 + amount_for_transfer_simple), 'Баланс получающего не соответсвует ожидаемому'

    def test_transfer_on_second_account_invalid(self, db_session:Session, api_manager: ApiManager, create_user_request: CreateUserRequest, create_two_deposit_accounts: CreateAccountResponse):
        account_1, account_2 = create_two_deposit_accounts

        account_from_db_1 = Account.get_account_by_id(db_session, account_1.id)
        account_from_db_2 = Account.get_account_by_id(db_session, account_2.id)

        balance_1 = account_from_db_1.balance
        balance_2 = account_from_db_2.balance

        transfer_account_request = TransferAccountRequest(
            fromAccountId=account_1.id,
            toAccountId=account_2.id,
            amount=499
        )

        response = api_manager.user_steps.transfer_account_invalid(create_user_request, transfer_account_request)

        assert response.json()["error"] == "Amount must be between 500 and 10000"

        account_from_db_1 = Account.get_account_by_id(db_session, account_1.id)
        account_from_db_2 = Account.get_account_by_id(db_session, account_2.id)

        assert account_from_db_1.balance == balance_1, 'Баланс не соответсвует ожидаемому'
        assert account_from_db_2.balance == balance_2, 'Баланс не соответсвует ожидаемому'
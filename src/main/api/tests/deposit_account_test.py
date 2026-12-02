import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest


@pytest.mark.api
class TestDepositAccount:
    def test_valid_deposit_account(self, api_manager: ApiManager,
                                   create_user_request: CreateUserRequest,
                                   create_account_response: CreateAccountResponse,
                                   db_session: Session):
        amount = 1000
        deposit_account_request = DepositAccountRequest(accountId=create_account_response.id, amount=amount)
        response = api_manager.user_steps.deposit_account(create_user_request, deposit_account_request)

        assert response.id == create_account_response.id, "id пополняемого и созданного счетов отличаются"
        assert response.balance == amount, "баланс счета не пополнился"

        balance_account_from_db = Account.get_balance(db_session, create_account_response.id)
        assert balance_account_from_db == amount, "баланс счета не пополнился"

    def test_invalid_deposit_account(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                                     create_account_response: CreateAccountResponse,
                                     db_session: Session):
        amount = 999
        deposit_account_request = DepositAccountRequest(accountId=create_account_response.id, amount=amount)
        api_manager.user_steps.invalid_deposit_account(create_user_request, deposit_account_request)

        response_transactions = api_manager.user_steps.get_transactions(create_user_request, create_account_response.id)

        assert response_transactions.balance == 0, "баланс счета изменился, не равен 0"

        balance_account_from_db = Account.get_balance(db_session, create_account_response.id)
        assert balance_account_from_db == 0, "баланс счета изменился, не равен 0"

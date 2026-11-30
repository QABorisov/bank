import pytest
from sqlalchemy.orm import Session
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.deposit_account_request import DepositAccountRequest


@pytest.mark.api
class TestDepositAccount:
    def test_valid_deposit_account(self, api_manager, create_user_request, create_account_response,
                                   db_session: Session):
        amount = 1000
        deposit_account_request = DepositAccountRequest(accountId=create_account_response.id, amount=amount)
        response = api_manager.user_steps.deposit_account(create_user_request, deposit_account_request)

        assert response.id == create_account_response.id
        assert response.balance == amount

        balance_account_from_db = Account.get_balance(db_session, create_account_response.id)
        assert balance_account_from_db == amount

    def test_invalid_deposit_account(self, api_manager, create_user_request, create_account_response,
                                     db_session: Session):
        amount = 999
        deposit_account_request = DepositAccountRequest(accountId=create_account_response.id, amount=amount)
        api_manager.user_steps.invalid_deposit_account(create_user_request, deposit_account_request)

        response_transactions = api_manager.user_steps.get_transactions(create_user_request, create_account_response.id)

        assert response_transactions.balance == 0

        balance_account_from_db = Account.get_balance(db_session, create_account_response.id)
        assert balance_account_from_db == 0

    #
    # def test_validdd_deposit_account(self, api_manager, create_user_request, create_account2_response):
    #     amount = 1000
    #     response_create_account = create_account2_response(create_user_request=create_user_request)
    #     deposit_account_request = DepositAccountRequest(accountId=response_create_account.id, amount=amount)
    #     response = api_manager.user_steps.deposit_account(create_user_request, deposit_account_request)
    #
    #
    #     assert response.balance == 1000
    #
    #
    # def test_invaliddddd_deposit_account(self, api_manager, create_user_request, create_account2_response):
    #     amount = 999
    #     response_create_account = create_account2_response(create_user_request=create_user_request)
    #     deposit_account_request = DepositAccountRequest(accountId=response_create_account.id, amount=amount)
    #     api_manager.user_steps.invalid_deposit_account(create_user_request, deposit_account_request)
    #
    #     response_transactions = api_manager.user_steps.get_transactions(create_user_request, response_create_account.id)
    #
    #     assert response_transactions.balance == 0

import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.transfer_request import TransferRequest


@pytest.mark.api
class TestTransfer:
    def test_valid_transfer(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                            create_account_and_deposit_response,
                            db_session: Session):
        amount_1 = 3000
        amount_2 = 1000
        response_deposit_account1 = create_account_and_deposit_response(
            create_user_request=create_user_request, amount=amount_1)
        response_deposit_account2 = create_account_and_deposit_response(
            create_user_request=create_user_request, amount=amount_2)
        transfer_request = TransferRequest(
            fromAccountId=response_deposit_account1.id,
            toAccountId=response_deposit_account2.id,
            amount=500
        )
        response = api_manager.user_steps.transfer(create_user_request, transfer_request)
        response_transactions = api_manager.user_steps.get_transactions(create_user_request,
                                                                        response_deposit_account2.id)

        assert response.fromAccountIdBalance == 2500, "баланс переводимого счета изменился на другую сумму"
        assert response_transactions.balance == 1500, "баланс пополняемого счета изменился на другую сумму"

        balance_account_1_from_db = Account.get_balance(db_session, response_deposit_account1.id)
        balance_account_2_from_db = Account.get_balance(db_session, response_deposit_account2.id)

        assert balance_account_1_from_db == 2500, "баланс переводимого счета изменился на другую сумму"
        assert balance_account_2_from_db == 1500, "баланс пополняемого счета изменился на другую сумму"

    def test_invalid_transfer(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                              create_account_and_deposit_response,
                              db_session: Session):
        amount_1 = 3000
        amount_2 = 1000
        response_deposit_account1 = create_account_and_deposit_response(
            create_user_request=create_user_request, amount=amount_1)
        response_deposit_account2 = create_account_and_deposit_response(
            create_user_request=create_user_request, amount=amount_2)
        transfer_request = TransferRequest(
            fromAccountId=response_deposit_account1.id,
            toAccountId=response_deposit_account2.id,
            amount=499
        )
        balance_before_transactions_from_db = Account.get_balance(db_session, response_deposit_account1.id)

        api_manager.user_steps.invalid_transfer(create_user_request, transfer_request)

        response_transactions_account_1 = api_manager.user_steps.get_transactions(create_user_request,
                                                                                  response_deposit_account1.id)
        response_transactions_account_2 = api_manager.user_steps.get_transactions(create_user_request,
                                                                                  response_deposit_account2.id)

        assert response_transactions_account_1.balance == 3000, "баланс переводимого счета изменился"
        assert response_transactions_account_2.balance == 1000, "баланс пополняемого счета изменился"

        balance_after_transactions_from_db = Account.get_balance(db_session, response_deposit_account1.id)

        assert balance_before_transactions_from_db == balance_after_transactions_from_db, "баланс переводимого счета изменился"

#

import pytest
from sqlalchemy.orm import Session

from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.models.credit_request import CreditRequest


@pytest.mark.api
class TestCreditRequest:

    def test_credit_request(self, api_manager, create_user_credit_request, create_account_user_credit_response,
                            db_session: Session):
        amount = 5000

        credit_request = CreditRequest(
            accountId=create_account_user_credit_response.id,
            amount=amount,
            termMonths=12
        )
        response = api_manager.user_credit_steps.credit(create_user_credit_request, credit_request)

        assert response.id == create_account_user_credit_response.id
        assert response.balance == amount

        credit_amount_from_db = Credit.get_amount(db_session, response.creditId)
        assert credit_amount_from_db == amount

        credit_id_from_db = Credit.get_credit_id_by_id(db_session, response.creditId)
        assert credit_id_from_db.id == response.creditId

    def test_user_credit_request(self, api_manager, create_user_request, create_account_response):
        amount = 5000

        credit_request = CreditRequest(
            accountId=create_account_response.id,
            amount=amount,
            termMonths=12
        )

        api_manager.user_credit_steps.credit_invalid(create_user_request, credit_request)

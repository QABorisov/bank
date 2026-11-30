import pytest
from sqlalchemy.orm import Session

from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.fixtures.db_fixture import db_session
from src.main.api.models.credit_repay_request import CreditRepayRequest



@pytest.mark.api
class TestCreditRepay:

    def test_credit_repay(self, api_manager, create_user_credit_request, credit_response, db_session):
        amount = 5000
        term_months = 12
        credit = credit_response(create_user_credit_request, term_months, amount)

        credit_repay_request = CreditRepayRequest(
            creditId=credit.creditId,
            accountId=credit.id,
            amount=amount
        )

        response = api_manager.user_credit_steps.credit_repay(create_user_credit_request, credit_repay_request)

        credit_history = api_manager.user_credit_steps.credit_history(create_user_credit_request)

        assert credit_history.credits[0].balance == 0
        assert credit_history.credits[0].creditId == response.creditId
        assert response.amountDeposited == amount

        credit_balance_from_db = Credit.get_balance(db_session, credit.creditId)
        credit_amount_from_db = Credit.get_amount(db_session, credit.creditId)
        assert credit_balance_from_db == 0
        assert credit_amount_from_db == amount

    def test_credit_double_repay(self, api_manager, create_user_credit_request, credit_repay_fixture,
                                 db_session: Session):
        amount = 5000
        term_months = 12
        credit = credit_repay_fixture(create_user_credit_request, term_months, amount)

        credit_repay_request = CreditRepayRequest(
            creditId=credit.creditId,
            accountId=credit.id,
            amount=amount
        )
        api_manager.user_credit_steps.credit_repay_invalid(create_user_credit_request, credit_repay_request)

        credit_history = api_manager.user_credit_steps.credit_history(create_user_credit_request)
        assert credit_history.credits[0].balance == 0

        credit_balance_from_db = Credit.get_balance(db_session, credit.creditId)
        assert credit_balance_from_db == 0

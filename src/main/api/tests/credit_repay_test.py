import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.fixtures.db_fixture import db_session
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_response import CreditResponse


@pytest.mark.api
class TestCreditRepay:

    def test_credit_repay(self, api_manager: ApiManager,
                          create_user_credit_request: CreateUserCreditRequest,
                          credit_response: CreditResponse,
                          db_session: Session):
        credit_repay_request = CreditRepayRequest(
            creditId=credit_response.creditId,
            accountId=credit_response.id,
            amount=credit_response.amount
        )

        response = api_manager.user_credit_steps.credit_repay(create_user_credit_request, credit_repay_request)

        credit_history = api_manager.user_credit_steps.credit_history(create_user_credit_request)

        assert credit_history.credits[0].balance == 0, "Баланс кредита не равен 0, не погашен"
        assert credit_history.credits[0].creditId == response.creditId, "id кредита не совпадает"
        assert response.amountDeposited == credit_response.amount, "сумма кредита не совпадает с запрошенной"

        credit_balance_from_db = Credit.get_balance(db_session, credit_response.creditId)
        credit_amount_from_db = Credit.get_amount(db_session, credit_response.creditId)
        assert credit_balance_from_db == 0, "Баланс кредита не равен 0, не погашен"
        assert credit_amount_from_db == credit_response.amount, "сумма кредита не совпадает с запрошенной"

    def test_credit_double_repay(self, api_manager: ApiManager,
                                 create_user_credit_request: CreateUserCreditRequest,
                                 credit_response: CreditResponse,
                                 db_session: Session):
        credit_repay_request = CreditRepayRequest(
            creditId=credit_response.creditId,
            accountId=credit_response.id,
            amount=credit_response.amount
        )

        api_manager.user_credit_steps.credit_repay(create_user_credit_request, credit_repay_request)
        api_manager.user_credit_steps.credit_repay_invalid(create_user_credit_request, credit_repay_request)

        credit_history = api_manager.user_credit_steps.credit_history(create_user_credit_request)
        assert credit_history.credits[0].balance == 0, "кредит не погашен, баланс не равен 0"

        credit_balance_from_db = Credit.get_balance(db_session, credit_response.creditId)
        assert credit_balance_from_db == 0, "кредит не погашен, баланс не равен 0"

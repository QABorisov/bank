import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.generators.data_generator import DataGenerator
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.api
class TestCreditRequest:

    def test_credit_request(self, api_manager: ApiManager,
                            create_user_credit_request: CreateUserCreditRequest,
                            db_session: Session,
                            credit_request_fixture):
        response = api_manager.user_credit_steps.credit(create_user_credit_request, credit_request_fixture)

        assert response.id == credit_request_fixture.accountId, "id счета на который запрошен кредит и начислен не совпадают"
        assert response.balance == credit_request_fixture.amount, "баланс кредита и запрошенная сумма не совпадают"

        credit_amount_from_db = Credit.get_amount(db_session, response.creditId)
        assert credit_amount_from_db == credit_request_fixture.amount, "сумма кредита и запрошенная не совпадают"

        credit_id_from_db = Credit.get_credit_id_by_id(db_session, response.creditId)
        assert credit_id_from_db.id == response.creditId, "id кредита не найден"

    def test_user_credit_request(self, api_manager: ApiManager,
                                 create_user_request: CreateUserRequest,
                                 create_account_response: CreateAccountResponse):
        credit_request = DataGenerator.generate_credit_request(
            account_id=create_account_response.id
        )

        api_manager.user_credit_steps.credit_invalid(create_user_request, credit_request)

from typing import Annotated

import pytest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.generators.data_generator import DataGenerator


@pytest.fixture
def create_user_credit_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserCreditRequest)
    api_manager.admin_steps.create_user_credit(user_request)
    return user_request


@pytest.fixture
def create_account_user_credit_response(api_manager, create_user_credit_request):
    response = api_manager.user_credit_steps.create_account(create_user_credit_request)
    return response


@pytest.fixture
def credit_request_fixture(create_account_user_credit_response):
    credit_request = DataGenerator.generate_credit_request(create_account_user_credit_response.id)
    return credit_request


@pytest.fixture
def credit_response_factory(api_manager):
    def _create(
            create_user_credit_request,
            term_months: int,
            amount: Annotated[int, "Сумма от 5000 до 15000"] = 0):
        create_account_user_credit_response = api_manager.user_credit_steps.create_account(create_user_credit_request)
        if 5000 <= amount <= 15000:
            credit_request = CreditRequest(
                accountId=create_account_user_credit_response.id,
                amount=amount,
                termMonths=term_months
            )
            response_credit_request = api_manager.user_credit_steps.credit(create_user_credit_request, credit_request)
            return response_credit_request

        raise ValueError(f"Сумма amount должна быть от 5000 до 15000, получено: {amount}")

    yield _create


@pytest.fixture
def credit_response(api_manager, create_user_credit_request, credit_request_fixture):
    response = api_manager.user_credit_steps.credit(create_user_credit_request, credit_request_fixture)
    return response


@pytest.fixture
def credit_repay(api_manager, create_user_credit_request, credit_response):
    credit_repay_request = CreditRepayRequest(
        creditId=credit_response.creditId,
        accountId=credit_response.id,
        amount=credit_response.amount
    )

    response = api_manager.user_credit_steps.credit_repay(create_user_credit_request, credit_repay_request)
    return response


@pytest.fixture
def credit_repay_factory(api_manager, credit_response):
    def _create_and_repay(
            create_user_credit_request,
            term_months: int,
            amount: Annotated[int, "Сумма от 5000 до 15000"] = 0):
        credit = credit_response(create_user_credit_request, term_months, amount)

        credit_repay_request = CreditRepayRequest(
            creditId=credit.creditId,
            accountId=credit.id,
            amount=amount
        )

        api_manager.user_credit_steps.credit_repay(create_user_credit_request, credit_repay_request)

        return credit

    yield _create_and_repay

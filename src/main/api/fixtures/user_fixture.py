import random
from typing import Annotated

import pytest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.generators.data_generator import DataGenerator


@pytest.fixture
def create_user_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request


@pytest.fixture
def create_account_response(api_manager, create_user_request):
    response = api_manager.user_steps.create_account(create_user_request)
    return response


@pytest.fixture
def deposit_account_request(api_manager, create_account_response):
    deposit_request = DataGenerator.generate_deposit_request(create_account_response.id)
    return deposit_request


@pytest.fixture
def deposit_account_invalid_request(api_manager, create_account_response):
    deposit_request = DataGenerator.generate_invalid_deposit_request(create_account_response.id)
    return deposit_request


@pytest.fixture
def create_account_and_deposit_response_factory(api_manager):
    def _create(create_user_request, amount: Annotated[int, "Сумма от 1000 до 9000"] = 0):
        response_create_account = api_manager.user_steps.create_account(create_user_request)
        if 1000 <= amount <= 9000:
            deposit_account_request = DepositAccountRequest(accountId=response_create_account.id, amount=amount)
            response_create_and_deposit = api_manager.user_steps.deposit_account(create_user_request,
                                                                                 deposit_account_request)
            return response_create_and_deposit
        raise ValueError(f"Сумма amount должна быть от 1000 до 9999, получено: {amount}")

    yield _create


@pytest.fixture
def create_account_and_deposit_response(api_manager):
    def _create(create_user_request):
        response_create_account = api_manager.user_steps.create_account(create_user_request)
        deposit_account_request = DataGenerator.generate_deposit_request(response_create_account.id)
        response_create_and_deposit = api_manager.user_steps.deposit_account(create_user_request,
                                                                             deposit_account_request)
        return response_create_and_deposit

    yield _create

from enum import Enum
from typing import Optional, Type

from dataclasses import dataclass
from src.main.api.models.base_model import BaseModel
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.create_user_credit_response import CreateUserCreditResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.credit_history_response import CreditHistoryResponse
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_repay_response import CreditRepayResponse
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.credit_response import CreditResponse
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.deposit_account_response import DepositAccountResponse
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse
from src.main.api.models.transactions_response import TransactionsResponse
from src.main.api.models.transfer_request import TransferRequest
from src.main.api.models.transfer_response import TransferResponse


@dataclass
class EndpointConfiguration:
    url: str
    request_model: Optional[Type[BaseModel]]
    response_model: Optional[Type[BaseModel]]


class EndPoint(Enum):
    ADMIN_CREATE_USER = EndpointConfiguration(
        url="admin/create",
        request_model=CreateUserRequest,
        response_model=CreateUserResponse
    )

    ADMIN_CREATE_USER_CREDIT = EndpointConfiguration(
        url="admin/create",
        request_model=CreateUserCreditRequest,
        response_model=CreateUserCreditResponse
    )

    ADMIN_DELETE_USER = EndpointConfiguration(
        url="admin/users",
        request_model=None,
        response_model=None
    )

    LOGIN_USER = EndpointConfiguration(
        request_model=LoginUserRequest,
        url="auth/token/login",
        response_model=LoginUserResponse
    )

    CREATE_ACCOUNT = EndpointConfiguration(
        request_model=None,
        url="account/create",
        response_model=CreateAccountResponse
    )

    DEPOSIT_ACCOUNT = EndpointConfiguration(
        request_model=DepositAccountRequest,
        url="account/deposit",
        response_model=DepositAccountResponse
    )

    TRANSACTIONS = EndpointConfiguration(
        request_model=None,
        url="account/transactions/",
        response_model=TransactionsResponse
    )

    TRANSFER = EndpointConfiguration(
        request_model=TransferRequest,
        url="account/transfer",
        response_model=TransferResponse
    )

    CREDIT = EndpointConfiguration(
        request_model=CreditRequest,
        url="credit/request",
        response_model=CreditResponse
    )

    CREDIT_REPAY = EndpointConfiguration(
        request_model=CreditRepayRequest,
        url="credit/repay",
        response_model=CreditRepayResponse
    )

    CREDIT_HISTORY = EndpointConfiguration(
        request_model=None,
        url="credit/history",
        response_model=CreditHistoryResponse
    )

import random

from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest


class DataGenerator:
    @staticmethod
    def get_credit_amount(min_val: int = 5000, max_val: int = 15000) -> float:
        return random.randrange(min_val, max_val + 1)

    @staticmethod
    def get_credit_term() -> int:
        return random.choice([6, 12, 24, 36, 48, 60])

    @classmethod
    def generate_credit_request(cls, account_id: int) -> CreditRequest:
        credit_request = CreditRequest(
            accountId=account_id,
            amount=cls.get_credit_amount(),
            termMonths=cls.get_credit_term()
        )
        return credit_request

    @staticmethod
    def get_amount_deposit(min_val: int = 1000, max_val: int = 9000) -> float:
        return random.randrange(min_val, max_val + 1)

    @classmethod
    def generate_deposit_request(cls, account_id: int) -> DepositAccountRequest:
        deposit_account_request = DepositAccountRequest(accountId=account_id, amount=cls.get_amount_deposit())
        return deposit_account_request

    @staticmethod
    def get_invalid_amount_deposit(min_val: int = 0, max_val: int = 999) -> float:
        return random.randrange(min_val, max_val + 1)

    @classmethod
    def generate_invalid_deposit_request(cls, account_id: int) -> DepositAccountRequest:
        deposit_account_request = DepositAccountRequest(accountId=account_id, amount=cls.get_invalid_amount_deposit())
        return deposit_account_request

    @staticmethod
    def get_amount_transfer(min_val: int = 500, max_val: int = 10000) -> float:
        return random.randrange(min_val, max_val + 1)

    @staticmethod
    def get_invalid_amount_transfer(min_val: int = 0, max_val: int = 499) -> float:
        return random.randrange(min_val, max_val + 1)

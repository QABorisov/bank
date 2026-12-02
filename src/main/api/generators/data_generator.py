import random

from src.main.api.models.credit_request import CreditRequest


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

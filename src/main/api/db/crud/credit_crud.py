from sqlalchemy.orm import Session
from src.main.api.db.models.credit_table import Credit


class CreditCrudDb:
    @staticmethod
    def get_credit_id_by_id(db: Session, credit_id: int) -> Credit | None:
        return db.query(Credit).filter_by(id=credit_id).first()

    @staticmethod
    def get_amount(db: Session, credit_id: int) -> float | None:
        return db.query(Credit.amount).filter_by(id=credit_id).scalar()

    @staticmethod
    def get_balance(db: Session, credit_id: int) -> float | None:
        return db.query(Credit.balance).filter_by(id=credit_id).scalar()

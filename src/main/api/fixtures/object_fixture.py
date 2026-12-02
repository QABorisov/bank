import logging
from typing import List, Any

import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_credit_response import CreateUserCreditResponse
from src.main.api.models.create_user_response import CreateUserResponse
from typing import List, Any


@pytest.fixture
def created_obj():
    objects: List[Any] = []
    yield objects
    clean_user(objects)


def clean_user(objeect: List[Any]):
    api_manager = ApiManager(objeect)
    for u in objeect:
        if isinstance(u, (CreateUserResponse, CreateUserCreditResponse)):
            api_manager.admin_steps.delete_user(u.id)
        else:
            logging.warning(f"Error in delete user_id = {u.id}")

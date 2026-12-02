import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.fixtures.api_fixture import api_manager
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.db.crud.user_crud import UserCrudDb as User
from sqlalchemy.orm import Session


@pytest.mark.api
class TestCreateUser:
    @pytest.mark.parametrize(
        "create_user_request",
        [RandomModelGenerator.generate(CreateUserRequest)]
    )
    def test_create_user_vaild(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                               db_session: Session):
        response = api_manager.admin_steps.create_user(create_user_request)
        assert create_user_request.username == response.username, "username не совпадает с созданным пользователем"
        assert create_user_request.role == response.role, "роль пользователя отличается от созданной"

        user_from_db = User.get_user_by_username(db_session, create_user_request.username)
        assert user_from_db.username == create_user_request.username, "Созданного пользователя нет в бд"

    @pytest.mark.parametrize(
        "username, password",
        [
            {"абв", "Pas!sw0rd"},
            {"ab", "Pas!sw0rd"},
            {"abv!", "Pas!sw0rd"},
            {"Max1", "Pas!sw0rд"},
            {"Max2", "Pas!sw0"},
            {"Max3", "pas!sw0rd"},
            {"Max4", "PASS!WORD"},
            {"Max5", "PASSSWORD"},
        ]
    )
    def test_create_user_invaild(self, username: str, password: str, api_manager: ApiManager, db_session: Session):
        create_user_request = CreateUserRequest(username=username, password=password, role="ROLE_USER")
        api_manager.admin_steps.create_user_invalid(create_user_request)

        user_from_db = User.get_user_by_username(db_session, create_user_request.username)
        assert user_from_db is None, "Пользователь создан, ошибка"

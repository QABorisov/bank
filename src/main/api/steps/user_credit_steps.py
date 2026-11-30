from src.main.api.foundation.endpoint import EndPoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.specs.request_specs import RequestsSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UserCreditSteps(BaseSteps):
    def create_account(self, create_user_credit_request: CreateUserCreditRequest):
        response = ValidateCrudRequester(
            RequestsSpecs.auth_headers(username=create_user_credit_request.username,
                                       password=create_user_credit_request.password),
            EndPoint.CREATE_ACCOUNT,
            ResponseSpecs.request_create()
        ).post()
        return response

    def credit(self, create_user_credit_request: CreateUserCreditRequest, credit_request: CreditRequest):
        response = ValidateCrudRequester(
            RequestsSpecs.auth_headers(
                username=create_user_credit_request.username,
                password=create_user_credit_request.password),
            EndPoint.CREDIT,
            ResponseSpecs.request_create()
        ).post(credit_request)
        return response

    def credit_invalid(self, create_user_request: CreateUserCreditRequest | CreateUserRequest,
                       credit_request: CreditRequest):
        response = CrudRequester(
            RequestsSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password),
            EndPoint.CREDIT,
            ResponseSpecs.request_forbidden()
        ).post(credit_request)
        return response

    def credit_repay(self, create_user_credit_request: CreateUserCreditRequest,
                     credit_repay_request: CreditRepayRequest):
        response = ValidateCrudRequester(
            RequestsSpecs.auth_headers(
                username=create_user_credit_request.username,
                password=create_user_credit_request.password),
            EndPoint.CREDIT_REPAY,
            ResponseSpecs.request_ok()
        ).post(credit_repay_request)
        return response

    def credit_repay_invalid(self,
                             create_user_credit_request: CreateUserCreditRequest,
                             credit_repay_request: CreditRepayRequest):
        response = CrudRequester(
            RequestsSpecs.auth_headers(
                username=create_user_credit_request.username,
                password=create_user_credit_request.password),
            EndPoint.CREDIT_REPAY,
            ResponseSpecs.request_entity()
        ).post(credit_repay_request)
        return response

    def credit_history(self, create_user_credit_request):
        response = ValidateCrudRequester(
            RequestsSpecs.auth_headers(
                username=create_user_credit_request.username,
                password=create_user_credit_request.password),
            EndPoint.CREDIT_HISTORY,
            ResponseSpecs.request_ok()
        ).get()
        return response

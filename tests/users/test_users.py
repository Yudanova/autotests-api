from http import HTTPStatus

import pytest

from clients.users.private_users_client import PrivateUsersClient
from clients.users.public_users_client import PublicUsersClient
from clients.users.users_schema import CreateUserRequestSchema, CreateUserResponseSchema, GetUserResponseSchema
from fixtures.users import UserFixture
from tools.allure.tags import AllureTag # import enum AllureTag
from tools.allure.epics import AllureEpic # import enum AllureEpic
from tools.allure.features import AllureFeature # import enum AllureFeature
from tools.allure.stories import AllureStory # import enum AllureStory
from allure_commons.types import Severity # Import enum Severity from Allure
from tools.assertions.base import assert_status_code
from tools.assertions.schema import validate_json_schema
from tools.assertions.users import assert_create_user_response, assert_get_user_response
from tools.fakers import fake
import allure

# Import the assertion function for validating user creation response
from tools.assertions.users import assert_create_user_response
from tools.fakers import fake


@pytest.mark.users
@pytest.mark.regression
@allure.tag(AllureTag.USERS, AllureTag.REGRESSION)
@allure.epic(AllureEpic.LMS)  # Added epic Using enum
@allure.feature(AllureFeature.USERS) # Added feature
@allure.parent_suite(AllureEpic.LMS) # allure.parent_suite == allure.epic
@allure.suite(AllureFeature.USERS) # allure.suite == allure.feature


class TestUsers:
    @pytest.mark.parametrize("email", ["mail.ru", "gmail.com", "example.com"])
    @allure.tag(AllureTag.CREATE_ENTITY)  # Using enum
    @allure.story(AllureStory.CREATE_ENTITY)  # Added story
    @allure.severity(Severity.BLOCKER) # Added severity
    @allure.title("Create user") # user friendly title
    @allure.sub_suite(AllureStory.CREATE_ENTITY) # allure.sub_suite == allure.story
    def test_create_user(self, email: str, public_users_client: PublicUsersClient):
        request = CreateUserRequestSchema(email=fake.email(domain=email))
        response = public_users_client.create_user_api(request)
        response_data = CreateUserResponseSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_create_user_response(request, response_data)

        validate_json_schema(response.json(), response_data.model_json_schema())

    @allure.tag(AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY) # Added story
    @allure.severity(Severity.CRITICAL)   # Added severity
    @allure.title("Get user me")# using enum
    @allure.sub_suite(AllureStory.GET_ENTITY)# allure.sub_suite == allure.story
    def test_get_user_me(
            self,
            function_user: UserFixture,
            private_users_client: PrivateUsersClient
    ):
        response = private_users_client.get_user_me_api()
        response_data = GetUserResponseSchema.model_validate_json(response.text)

        assert_status_code(response.status_code, HTTPStatus.OK)
        assert_get_user_response(response_data, function_user.response)

        validate_json_schema(response.json(), response_data.model_json_schema())

# python -m pytest -m regression -s -v
# python -m pytest -m "regression" --alluredir=./allure-results
# python -m pytest -m "users" --alluredir=./allure-results

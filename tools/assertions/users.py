import allure
from clients.users.users_schema import (
    CreateUserRequestSchema,
    CreateUserResponseSchema,
    GetUserResponseSchema,
    UserSchema,
)
from tools.assertions.base import assert_equal
from tools.logger import get_logger  # Import logger factory function

logger = get_logger("USERS_ASSERTIONS")  # Initialize logger instance for user assertions


@allure.step("Check create user response") # Added allure step
def assert_create_user_response(request: CreateUserRequestSchema, response: CreateUserResponseSchema):
    """
    Verify that the create user API response matches the request payload.

    :param request: Original user creation request payload.
    :param response: API response containing created user data.
    :raises AssertionError: If any field does not match.
    """
    # Log the start of the assertion
    logger.info("Check create user response")

    # Keep the rest of the implementation unchanged

    assert_equal(response.user.email, request.email, "email")
    assert_equal(response.user.last_name, request.last_name, "last_name")
    assert_equal(response.user.first_name, request.first_name, "first_name")
    assert_equal(response.user.middle_name, request.middle_name, "middle_name")

@allure.step("Check user") # Added allure step
def assert_user(actual: UserSchema, expected: UserSchema):
    """
    Verify that actual user data matches the expected user data.

    :param actual: Actual user data object.
    :param expected: Expected user data object.
    :raises AssertionError: If any field does not match.
    """
    # Log the start of the assertion
    logger.info("Check user")

    # Keep the rest of the implementation unchanged

    assert_equal(actual.id, expected.id, "id")
    assert_equal(actual.email, expected.email, "email")
    assert_equal(actual.last_name, expected.last_name, "last_name")
    assert_equal(actual.first_name, expected.first_name, "first_name")
    assert_equal(actual.middle_name, expected.middle_name, "middle_name")

@allure.step("Check get user response") # Added allure step
def assert_get_user_response(
        get_user_response: GetUserResponseSchema,
        create_user_response: CreateUserResponseSchema):
    """
    Verify that the get user API response matches the create user response.

    :param get_user_response: API response from the get user endpoint.
    :param create_user_response: API response from the create user endpoint.
    :raises AssertionError: If user data does not match.
    """
    # Log the start of the assertion
    logger.info("Check get user response")

    # Keep the rest of the implementation unchanged
    assert_user(get_user_response.user, create_user_response.user)
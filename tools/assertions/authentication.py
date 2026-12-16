import allure
from clients.authentication.authentication_schema import LoginResponseSchema
from tools.assertions.base import assert_equal, assert_is_true
from tools.logger import get_logger  # Import logger factory function

# Initialize logger instance for authentication assertions
logger = get_logger("AUTHENTICATION_ASSERTIONS")


@allure.step("Check login response")
def assert_login_response(response: LoginResponseSchema):
    """
    Verify that the authentication login response contains valid tokens.

    :param response: API response object containing authentication tokens.
    :raises AssertionError: If any validation condition fails.
    """
    # Log the start of the assertion
    logger.info("Check login response")

    # Keep the rest of the implementation unchanged

    assert_equal(response.token.token_type, "bearer", "token_type")
    assert_is_true(response.token.access_token, "access_token")
    assert_is_true(response.token.refresh_token, "refresh_token")
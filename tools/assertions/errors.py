import allure
from clients.errors_schema import ValidationErrorSchema, ValidationErrorResponseSchema, InternalErrorResponseSchema
from tools.assertions.base import assert_equal, assert_length
from tools.logger import get_logger  # Import logger factory function

logger = get_logger("ERRORS_ASSERTIONS")  # Initialize logger instance for error assertions



@allure.step("Check validation error")  # Added allure step
def assert_validation_error(actual: ValidationErrorSchema, expected: ValidationErrorSchema):
    """
    Verifies that a validation error object matches the expected value.

    Args:
        actual (ValidationErrorSchema): The actual validation error.
        expected (ValidationErrorSchema): The expected validation error.

    Raises:
        AssertionError: If any of the fields do not match.
    """
    # Log the start of the assertion
    logger.info("Check validation error")

    # Keep the rest of the implementation unchanged

    assert_equal(actual.type, expected.type, "type")
    assert_equal(actual.input, expected.input, "input")
    assert_equal(actual.context, expected.context, "context")
    assert_equal(actual.message, expected.message, "message")
    assert_equal(actual.location, expected.location, "location")


@allure.step("Check validation error response")  # Added allure step
def assert_validation_error_response(
    actual: ValidationErrorResponseSchema,
    expected: ValidationErrorResponseSchema
):
    """
    Verifies that an API response containing validation errors
    (`ValidationErrorResponseSchema`) matches the expected value.

    Args:
        actual (ValidationErrorResponseSchema): The actual API response.
        expected (ValidationErrorResponseSchema): The expected API response.

    Raises:
        AssertionError: If any of the fields do not match.
    """
    # Log the start of the assertion
    logger.info("Check validation error response")

    # Keep the rest of the implementation unchanged

    assert_length(actual.details, expected.details, "details")

    for index, detail in enumerate(expected.details):
        assert_validation_error(actual.details[index], detail)

@allure.step("Check internal error response")  # Added allure step
def assert_internal_error_response(
        actual: InternalErrorResponseSchema,
        expected: InternalErrorResponseSchema
):
    """
        Verify an internal server error response, such as a 404 (File not found) error.

        :param actual: Actual API response.
        :param expected: Expected API response.
        :raises AssertionError: If field values do not match.
        """
    # Log the start of the assertion
    logger.info("Check internal error response")

    # Keep the rest of the implementation unchanged

    assert_equal(actual.details, expected.details, "details")


# python -m pytest -m "regression" --alluredir=./allure-results
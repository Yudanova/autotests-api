from typing import Any, Sized
import allure
from tools.logger import get_logger  # Import logger factory function

logger = get_logger("BASE_ASSERTIONS")  # Initialize logger instance for base assertions


@allure.step("Check that response status code equals to {expected}") # Added allure step
def assert_status_code(actual: int, expected: int):
    """
    Verify that the actual HTTP response status code matches the expected value.

    :param actual: Actual response status code.
    :param expected: Expected response status code.
    :raises AssertionError: If the status codes do not match.
    """
    logger.info(f"Check that response status code equals to {expected}")  # Log assertion start

    assert actual == expected, (
        f'Incorrect response status code. '
        f'Expected status code: {expected}. '
        f'Actual status code: {actual}'
    )


@allure.step("Check that {name} equals to {expected}")
def assert_equal(actual: Any, expected: Any, name: str):
    """
    Verify that the actual value is equal to the expected value.

    :param name: Name of the field or value being validated.
    :param actual: Actual value.
    :param expected: Expected value.
    :raises AssertionError: If the actual value does not equal the expected value.
    """
    logger.info(f'Check that "{name}" equals to {expected}')  # Log assertion start

    assert actual == expected, (
        f'Incorrect value: "{name}". '
        f'Expected value: {expected}. '
        f'Actual value: {actual}'
    )


@allure.step("Check that {name} is true")
def assert_is_true(actual: Any, name: str):
    """
    Verify that the actual value evaluates to True.

    :param name: Name of the field or value being validated.
    :param actual: Actual value.
    :raises AssertionError: If the actual value evaluates to False.
    """
    logger.info(f'Check that "{name}" is true')  # Log assertion start

    assert actual, (
        f'Incorrect value: "{name}". '
        f'Expected true value but got: {actual}'
    )


def assert_length(actual: Sized, expected: Sized, name: str):
    """
    Verify that the lengths of two sized objects are equal.

    :param name: Name of the object being validated.
    :param actual: Actual object.
    :param expected: Expected object.
    :raises AssertionError: If the lengths do not match.
    """
    with allure.step(f"Check that length of {name} equals to {len(expected)}"):
        logger.info(f'Check that length of "{name}" equals to {len(expected)}')  # Log assertion start

        assert len(actual) == len(expected), (
            f'Incorrect object length: "{name}". '
            f'Expected length: {len(expected)}. '
            f'Actual length: {len(actual)}'
        )

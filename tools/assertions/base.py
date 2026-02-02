from typing import Any, Sized
import allure

@allure.step("Check that response status code equals to {expected}")  # Added allure step
def assert_status_code(actual: int, expected: int):
    """
    Verifies that the actual response status code matches the expected one.

    :param actual: The actual response status code.
    :param expected: The expected status code.
    :raises AssertionError: If the status codes do not match
    """
    assert actual == expected, (
        f'Incorrect response status code. '
        f'Expected status code: {expected}. '
        f'Actual status code: {actual}'
    )

@allure.step("Check that {name} equals to {expected}")   # Added allure step
def assert_equal(actual: Any, expected: Any, name: str):
    """
    Verifies that the actual value is equal to the expected value.

    :param name: Name of the value being checked.
    :param actual: The actual value.
    :param expected: The expected value.
    :raises AssertionError: If the actual value does not match the expected value.
    """
    assert actual == expected, (
        f'Incorrect value: "{name}". '
        f'Expected value: {expected}. '
        f'Actual value: {actual}'
    )
@allure.step("Check that {name} is true")  # Added allure step
def assert_is_true(actual: Any, name: str):
    """
    Verifies that the actual value is true.

    :param name: Name of the value being checked.
    :param actual: The actual value.
    :raises AssertionError: If the actual value is false.
    """
    assert actual, (
        f'Incorrect value: "{name}". '
        f'Expected true value but got: {actual}'
    )


def assert_length(actual: Sized, expected: Sized, name: str):
    """
    Verifies that the lengths of two objects are equal.

    Args:
        actual (Sized): The actual object.
        expected (Sized): The expected object.
        name (str): The name of the object being checked.

    Raises:
        AssertionError: If the lengths do not match.
    """
    with allure.step(f"Check that length of {name} equals to {len(expected)}"):
        assert len(actual) == len(expected), (
            f'Incorrect object length: "{name}". '
            f'Expected length: {len(expected)}. '
            f'Actual length: {len(actual)}'
    )


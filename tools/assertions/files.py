import httpx
import allure
from clients.errors_schema import ValidationErrorResponseSchema, ValidationErrorSchema, InternalErrorResponseSchema
from clients.files.files_schema import (
    CreateFileResponseSchema,
    CreateFileRequestSchema,
    FileSchema,
    GetFileResponseSchema,
)
from config import settings
from tools.assertions.base import assert_equal
from tools.assertions.errors import assert_validation_error_response, assert_internal_error_response
from tools.logger import get_logger  # Import logger factory function

logger = get_logger("FILES_ASSERTIONS")  # Initialize logger instance for file assertions


@allure.step("Check create file response")
def assert_create_file_response(request: CreateFileRequestSchema, response: CreateFileResponseSchema):
    """
    Verify that the create file API response matches the request payload.

    :param request: Original file creation request payload.
    :param response: API response containing created file metadata.
    :raises AssertionError: If any field does not match.
    """
    # Log the start of the assertion
    logger.info("Check create file response")

    # Keep the rest of the implementation unchanged

    # Use the host value from the settings
    expected_url = f"{settings.http_client.client_url}static/{request.directory}/{request.filename}"

    assert_equal(str(response.file.url), expected_url, "url")
    assert_equal(response.file.filename, request.filename, "filename")
    assert_equal(response.file.directory, request.directory, "directory")


def assert_file_is_accessible(url: str):
    """
    Checks that the file is available at the specified URL.

    :param url: Link to the file.

    :raises AssertionError: If the file is not available.
    """
    response = httpx.get(url)
    assert response.status_code == 200, f"The file is not available at the URL.: {url}"

@allure.step("Check file")
def assert_file(actual: FileSchema, expected: FileSchema):
    """
    Verify that actual file metadata matches the expected file data.

    :param actual: Actual file metadata object.
    :param expected: Expected file metadata object.
    :raises AssertionError: If any field does not match.
    """
    # Log the start of the assertion
    logger.info("Check file")

    # Keep the rest of the implementation unchanged

    assert_equal(actual.id, expected.id, "id")
    assert_equal(actual.url, expected.url, "url")
    assert_equal(actual.filename, expected.filename, "filename")
    assert_equal(actual.directory, expected.directory, "directory")

@allure.step("Check get file response") # added allure step
def assert_get_file_response(
        get_file_response: GetFileResponseSchema,
        create_file_response: CreateFileResponseSchema):
    """
    Verify that the get file API response matches the create file response.

    :param get_file_response: API response from the get file endpoint.
    :param create_file_response: API response from the create file endpoint.
    :raises AssertionError: If file metadata does not match.
    """
    # Log the start of the assertion
    logger.info("Check get file response")

    # Keep the rest of the implementation unchanged

    assert_file(get_file_response.file, create_file_response.file)

@allure.step("Check create file with empty filename response")  # Added allure step
def assert_create_file_with_empty_filename_response(actual: ValidationErrorResponseSchema):
    """
    Verifies that the response for creating a file with an empty filename
    matches the expected validation error.

    Args:
        actual (ValidationErrorResponseSchema): The API response with a validation error to be checked.

    Raises:
        AssertionError: If the actual response does not match the expected one.
    """
    # Log the start of the assertion
    logger.info("Check create file with empty filename response")

    # Keep the rest of the implementation unchanged

    expected = ValidationErrorResponseSchema(
        details=[
            ValidationErrorSchema(
                type="string_too_short",
                input="", # Empty directory
                context={"min_length": 1}, # min length = 1
                message="String should have at least 1 character", # error message
                location=["body", "filename"] # # error occur in the response body "directory" directory.
            )
        ]
    )

    assert_validation_error_response(actual, expected)

@allure.step("Check create file with empty directory response")  # Added allure step
def assert_create_file_with_empty_directory_response(actual: ValidationErrorResponseSchema):
    """
    Verifies that the response for creating a file with an empty directory value
    matches the expected validation error.

    Args:
        actual (ValidationErrorResponseSchema): The API response with a validation error to be checked.

    Raises:
        AssertionError: If the actual response does not match the expected one.
    """
    # Log the start of the assertion
    logger.info("Check create file with empty directory response")

    # Keep the rest of the implementation unchanged

    expected = ValidationErrorResponseSchema(
        details=[
            ValidationErrorSchema(
                type="string_too_short",
                input="",
                context={"min_length": 1},
                message="String should have at least 1 character",
                location=["body", "directory"]
            )
        ]
    )
    assert_validation_error_response(actual, expected)

@allure.step("Check file not found response")  # Добавили allure шаг
def assert_file_not_found_response(actual: InternalErrorResponseSchema):
    """
        Verify the error response when the requested file is not found on the server.

        :param actual: Actual API error response.
        :raises AssertionError: If the response does not match the expected "File not found" error.
        """
    # Log the start of the assertion
    logger.info("Check file not found response")

    # Keep the rest of the implementation unchanged
    expected = InternalErrorResponseSchema(details="File not found")
    assert_internal_error_response(actual, expected)



@allure.step("Check get file with incorrect file id response")  # Added allure step
def assert_get_file_with_incorrect_file_id_response(actual: ValidationErrorResponseSchema):
    """
    Verifies that the response for getting a file with an incorrect file_id
    matches the expected UUID parsing validation error.

    Args:
        actual (ValidationErrorResponseSchema): The API response with a validation error.

    Raises:
        AssertionError: If the actual response does not match the expected error.
    """
    # Log the start of the assertion
    logger.info("Check get file with incorrect file id response")

    # Keep the rest of the implementation unchanged

    expected = ValidationErrorResponseSchema(
        details=[
            ValidationErrorSchema(
                type="uuid_parsing",
                input="incorrect-file-id",
                context={
                    "error": (
                        "invalid character: expected an optional prefix of `urn:uuid:` "
                        "followed by [0-9a-fA-F-], found `i` at 1"
                    )
                },
                message=(
                    "Input should be a valid UUID, invalid character: expected an optional prefix "
                    "of `urn:uuid:` followed by [0-9a-fA-F-], found `i` at 1"
                ),
                location=["path", "file_id"]
            )
        ]
    )

    assert_validation_error_response(actual, expected)


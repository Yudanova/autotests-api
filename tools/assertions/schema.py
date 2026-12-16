from typing import Any
import allure
from jsonschema import validate
from jsonschema.validators import Draft202012Validator
from tools.logger import get_logger  # Import logger factory function

logger = get_logger("SCHEMA_ASSERTIONS")  # Initialize logger instance for schema assertions


@allure.step("Validating JSON schema") # Added allure step
def validate_json_schema(instance: Any, schema: dict) -> None:
    """
    Validate that a JSON object conforms to the specified JSON Schema.

    :param instance: JSON payload to validate.
    :param schema: Expected JSON Schema definition.
    :raises jsonschema.exceptions.ValidationError: If the instance does not conform to the schema.
    """
    # Log the start of JSON schema validation
    logger.info("Validating JSON schema")

    validate(
        schema=schema,
        instance=instance,
        format_checker=Draft202012Validator.FORMAT_CHECKER,
    )
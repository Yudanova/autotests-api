import pytest

from tools.allure.environment import create_allure_environment_file


@pytest.fixture(scope="session", autouse=True)
def save_allure_environment_file():
    """
    Session-scoped fixture that generates Allure environment metadata upon test suite teardown.
    """
    # Execute the test session before generating the environment report
    yield
    # Create environment.properties once all tests have finished
    create_allure_environment_file()
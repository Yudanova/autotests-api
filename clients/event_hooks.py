import allure
from httpx import Request

from tools.http.curl import make_curl_from_request


def curl_event_hook(request: Request):
    """
    Event hook that automatically attaches a generated cURL command
    to the Allure report.

    Args:
        request (Request): The HTTP request passed to the httpx client.
    """
    # Generate a cURL command from the request object
    curl_command = make_curl_from_request(request)

    # Attach the generated cURL command to the Allure report
    allure.attach(curl_command, "cURL command", allure.attachment_type.TEXT)
from httpx import Client
from clients.event_hooks import curl_event_hook
from config import settings

def get_public_http_client() -> Client:
    """
    This function creates an instance of httpx.Client with basic configuration.

    :return: A ready-to-use httpx.Client object.
    """
    return Client(
        timeout=settings.http_client.timeout,  # The timeout is now taken from the settings
        base_url=settings.http_client.client_url, # The base URL is also taken from the settings
        event_hooks={"request": [curl_event_hook]}
    )





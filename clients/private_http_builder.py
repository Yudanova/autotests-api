from functools import lru_cache
from httpx import Client
from pydantic import BaseModel
from clients.authentication.authentication_client import get_authentication_client
# Importing the LoginRequestSchema model
from clients.authentication.authentication_schema import LoginRequestSchema
from clients.event_hooks import curl_event_hook
from config import settings

# Added suffix Schema instead of Dict
class AuthenticationUserSchema(BaseModel):  # Inherit from BaseModel instead of TypedDict
    email: str
    password: str
    model_config = {"frozen": True}

@lru_cache(maxsize=None)
def get_private_http_client(user: AuthenticationUserSchema) -> Client:
    authentication_client = get_authentication_client()

    # Using the LoginRequestSchema model
    # Values are now accessed through attributes instead of dictionary keys
    login_request = LoginRequestSchema(email=user.email, password=user.password)
    login_response = authentication_client.login(login_request)

    return Client(
        timeout=settings.http_client.timeout,  # Use the timeout value from the settings
        base_url=settings.http_client.client_url,  # Use the server address from the settings
        headers={"Authorization": f"Bearer {login_response.token.access_token}"},
        event_hooks={"request": [curl_event_hook]}
    )


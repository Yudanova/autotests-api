import allure
from httpx import Response

from clients.api_client import APIClient
from clients.authentication.authentication_schema import (
    LoginRequestSchema,
    LoginResponseSchema,
    RefreshRequestSchema,
)
from clients.public_http_builder import get_public_http_client
from tools.routes import APIRoutes


class AuthenticationClient(APIClient):
    """
    Client for interacting with /api/v1/authentication.
    """

    @allure.step("Authenticate user")
    def login_api(self, request: LoginRequestSchema) -> Response:
        """
        Method for authenticating a user.

        :param request: Request payload containing email and password.
        :return: Server response as an httpx.Response object.
        """
        return self.post(
            f"{APIRoutes.AUTHENTICATION}/login",
            json=request.model_dump(by_alias=True),
        )

    @allure.step("Refresh authentication token")
    def refresh_api(self, request: RefreshRequestSchema) -> Response:
        """
        Method for refreshing the authorization token.

        :param request: Request payload containing refreshToken.
        :return: Server response as an httpx.Response object.
        """
        return self.post(
            f"{APIRoutes.AUTHENTICATION}/refresh",
            json=request.model_dump(by_alias=True),
        )

    def login(self, request: LoginRequestSchema) -> LoginResponseSchema:
        response = self.login_api(request)
        return LoginResponseSchema.model_validate_json(response.text)


def get_authentication_client() -> AuthenticationClient:
    """
    Creates an instance of AuthenticationClient with a preconfigured HTTP client.

    :return: A ready-to-use AuthenticationClient instance.
    """
    return AuthenticationClient(client=get_public_http_client())
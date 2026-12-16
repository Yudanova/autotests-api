import allure
from httpx import Response

from clients.api_client import APIClient
from clients.public_http_builder import get_public_http_client
from clients.users.users_schema import CreateUserResponseSchema, CreateUserRequestSchema
from tools.routes import APIRoutes


class PublicUsersClient(APIClient):
    """
    Client for interacting with /api/v1/users.
    """

    @allure.step("Create user")
    def create_user_api(self, request: CreateUserRequestSchema) -> Response:
        """
        Method for creating a new user.

        :param request: Request payload containing email, password, lastName, firstName, and middleName.
        :return: Server response as an httpx.Response object.
        """
        return self.post(APIRoutes.USERS, json=request.model_dump(by_alias=True))

    def create_user(self, request: CreateUserRequestSchema) -> CreateUserResponseSchema:
        response = self.create_user_api(request)
        return CreateUserResponseSchema.model_validate_json(response.text)


def get_public_users_client() -> PublicUsersClient:
    """
    Creates an instance of PublicUsersClient with a preconfigured HTTP client.

    :return: A ready-to-use PublicUsersClient instance.
    """
    return PublicUsersClient(client=get_public_http_client())
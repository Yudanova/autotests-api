import allure
from httpx import Response

from clients.api_client import APIClient
from clients.private_http_builder import AuthenticationUserSchema, get_private_http_client
from clients.users.users_schema import GetUserResponseSchema, UpdateUserRequestSchema
from tools.routes import APIRoutes


class PrivateUsersClient(APIClient):
    """
    Client for interacting with /api/v1/users.
    """

    @allure.step("Get user me")
    def get_user_me_api(self) -> Response:
        """
        Method for retrieving the current user.

        :return: Server response as an httpx.Response object.
        """
        return self.get(f"{APIRoutes.USERS}/me")

    @allure.step("Get user by id {user_id}")
    def get_user_api(self, user_id: str) -> Response:
        """
        Method for retrieving a user by ID.

        :param user_id: User identifier.
        :return: Server response as an httpx.Response object.
        """
        return self.get(f"{APIRoutes.USERS}/{user_id}")

    @allure.step("Update user by id {user_id}")
    def update_user_api(self, user_id: str, request: UpdateUserRequestSchema) -> Response:
        """
        Method for updating a user by ID.

        :param user_id: User identifier.
        :param request: Request payload containing email, lastName, firstName, and middleName.
        :return: Server response as an httpx.Response object.
        """
        return self.patch(f"{APIRoutes.USERS}/{user_id}", json=request.model_dump(by_alias=True))

    @allure.step("Delete user by id {user_id}")
    def delete_user_api(self, user_id: str) -> Response:
        """
        Method for deleting a user by ID.

        :param user_id: User identifier.
        :return: Server response as an httpx.Response object.
        """
        return self.delete(f"{APIRoutes.USERS}/{user_id}")

    def get_user(self, user_id: str) -> GetUserResponseSchema:
        response = self.get_user_api(user_id)
        return GetUserResponseSchema.model_validate_json(response.text)


def get_private_users_client(user: AuthenticationUserSchema) -> PrivateUsersClient:
    """
    Creates an instance of PrivateUsersClient with a preconfigured HTTP client.

    :param user: User credentials for authentication.
    :return: A ready-to-use PrivateUsersClient instance.
    """
    return PrivateUsersClient(client=get_private_http_client(user))
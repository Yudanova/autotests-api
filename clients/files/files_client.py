import allure
from httpx import Response

from clients.api_client import APIClient
from clients.files.files_schema import CreateFileRequestSchema, CreateFileResponseSchema
from clients.private_http_builder import AuthenticationUserSchema, get_private_http_client
from tools.routes import APIRoutes


class FilesClient(APIClient):
    """
    Client for interacting with /api/v1/files.
    """

    @allure.step("Get file by id {file_id}")
    def get_file_api(self, file_id: str) -> Response:
        """
        Method for retrieving a file by ID.

        :param file_id: File identifier.
        :return: Server response as an httpx.Response object.
        """
        return self.get(f"{APIRoutes.FILES}/{file_id}")

    @allure.step("Create file")
    def create_file_api(self, request: CreateFileRequestSchema) -> Response:
        """
        Method for creating a file.

        :param request: Request payload containing filename, directory, and upload_file.
        :return: Server response as an httpx.Response object.
        """
        return self.post(
            APIRoutes.FILES,
            data=request.model_dump(by_alias=True, exclude={"upload_file"}),
            files={"upload_file": request.upload_file.read_bytes()},
        )

    @allure.step("Delete file by id {file_id}")
    def delete_file_api(self, file_id: str) -> Response:
        """
        Method for deleting a file by ID.

        :param file_id: File identifier.
        :return: Server response as an httpx.Response object.
        """
        return self.delete(f"{APIRoutes.FILES}/{file_id}")

    def create_file(self, request: CreateFileRequestSchema) -> CreateFileResponseSchema:
        """
        High-level method for creating a file and returning a structured response.

        :param request: Pydantic schema with file creation data.
        :return: Pydantic response schema with file data.
        """
        response = self.create_file_api(request)
        return CreateFileResponseSchema.model_validate_json(response.text)


def get_files_client(user: AuthenticationUserSchema) -> FilesClient:
    """
    Creates an instance of FilesClient with a preconfigured HTTP client.

    :param user: User credentials for authentication.
    :return: A ready-to-use FilesClient instance.
    """
    return FilesClient(client=get_private_http_client(user))
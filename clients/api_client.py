from typing import Any

from httpx import Client, URL, Response, QueryParams
from httpx._types import RequestData, RequestFiles
import allure

class APIClient:

    def __init__(self, client: Client):
        """
        A basic API client that accepts an httpx.Client object.
        :param client: an instance of httpx.Client used to perform HTTP requests.

        """
        self.client = client

    @allure.step("Make GET request to {url}")  # Added allure step
    def get(self, url: URL | str, params: QueryParams | None = None) -> Response:
        """
        Performs a GET request.
        :param url: The URL of the endpoint.
        :param params: GET request parameters (e.g., ?key=value).
        :return: A Response object containing the response data

        """
        return self.client.get(url, params=params)

    @allure.step("Make POST request to {url}")  # Added allure step
    def post(
            self,
            url: URL | str,
            json: Any | None = None,
            data: RequestData | None = None,
            files: RequestFiles | None = None
    ) -> Response:
        """
        Performs a POST request.
        :param url: The URL of the endpoint.
        :param json: Data in JSON format.
        :param data: Form-encoded data (e.g., application/x-www-form-urlencoded).
        :param files: Files to upload to the server.
        :return: A Response object containing the response data.

        """
        return self.client.post(url, json=json, data=data, files=files)

    @allure.step("Make PATCH request to {url}")  # Added allure step
    def patch(self, url: URL | str, json: Any | None = None) -> Response:
        """
        Performs a PATCH request (partial data update).
        :param url: The URL of the endpoint.
        :param json: Data to update in JSON format.
        :return: A Response object containing the response data.

        """
        return self.client.patch(url, json=json)

    @allure.step("Make DELETE request to {url}")  # Added allure step
    def delete(self, url: URL | str) -> Response:
        """
        Performs a DELETE request (data deletion).
        :param url: The URL of the endpoint.
        :return: A Response object containing the response data

        """
        return self.client.delete(url)
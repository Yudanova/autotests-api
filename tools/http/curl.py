from httpx import Request, RequestNotRead


def make_curl_from_request(request: Request) -> str:
    """
Generates a cURL command from httpx HTTP request.

Args:
    request (Request): The HTTP request from which the cURL command will be constructed.

Returns:
    str: A cURL command string that includes the HTTP method, URL, headers,
        and request body (if present).
"""
    # Create a list with the base cURL command, including method and URL
    result: list[str] = [f"curl -X '{request.method}'", f"'{request.url}'"]

    # Add headers in the format -H "Header: Value"
    for header, value in request.headers.items():
        result.append(f"-H '{header}: {value}'")

    # Add the request body if it exists (e.g., for POST, PUT)
    try:
        if body := request.content:
            result.append(f"-d '{body.decode('utf-8')}'")
    except RequestNotRead:
        pass

    # Join all parts with line breaks, excluding a trailing backslash
    return " \\\n  ".join(result)
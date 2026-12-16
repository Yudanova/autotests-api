from pydantic import BaseModel, HttpUrl, FilePath
from pydantic_settings import BaseSettings, SettingsConfigDict


class HTTPClientConfig(BaseModel):
    url: HttpUrl
    timeout: float

    @property
    def client_url(self) -> str:
        return str(self.url)


class TestDataConfig(BaseModel):
    image_png_file: FilePath



class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.

    This class uses Pydantic BaseSettings to automatically read configuration
    values from a `.env` file and environment variables, supporting nested
    structures and custom encoding.

    Attributes:
        test_data (TestDataConfig): Configuration related to test data.
        http_client (HTTPClientConfig): Configuration for the HTTP client.
    """

    model_config = SettingsConfigDict(
        env_file=".env",              # Specifies which file to read settings from/ if by default .env.local - env_file=f".env.{os.getenv('ENV', 'local')}"

        env_file_encoding="utf-8",    # Specifies the encoding of the file
        env_nested_delimiter=".",     # Specifies the delimiter for nested environment variables
    )

    test_data: TestDataConfig
    http_client: HTTPClientConfig



# print(Settings())
settings = Settings()  # Initialize settings


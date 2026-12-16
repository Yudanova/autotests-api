from pydantic import BaseModel, HttpUrl, Field, FilePath
# Import the pre-created instance of the Fake class
from tools.fakers import fake

class FileSchema(BaseModel):
    """
    Description file.
    """
    id: str
    url: HttpUrl
    filename: str
    directory: str



class CreateFileRequestSchema(BaseModel):
    """
    Description of the request structure for creating a file.
    """
    # Added random filename generation with PNG extension
    filename: str = Field(default_factory=lambda: f"{fake.uuid4()}.png")
    # Directory is kept static so all test files on the server go into one folder
    directory: str = Field(default="tests")
    upload_file: FilePath


class GetFileResponseSchema(BaseModel):
    """
    Description of the structure of a file retrieval request.
    """
    file: FileSchema



#default_factory, the filename will be automatically generated as a random UUID followed by .png:
#create_file_request = CreateFileRequestSchema(upload_file="file_data")
#directory:
# keep the static value `"tests"` to simplify testing — all uploaded test files will go into a single folder.


class CreateFileResponseSchema(BaseModel):
    """
     Description the Response structure for creation the file.
    """
    file: FileSchema















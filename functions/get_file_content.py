import os
from config import MAX_CHARS
from google.genai import types
from functions.validate_file_and_dir_path import validate_file_and_dir_path, PathType

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Get file content in a specified directory relative to the working directory, maximum {MAX_CHARS} characters, the rest of the content is truncated.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read content from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)


def get_file_content(working_directory: str, file_path: str) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    validation_error = validate_file_and_dir_path(
        working_directory, path=file_path, type=PathType.FILE
    )

    if validation_error:
        return validation_error

    with open(target_file, "r") as file:
        file_content = file.read(MAX_CHARS)

        # After reading the first MAX_CHARS...
        if file.read(1):
            file_content += (
                f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            )

        return file_content

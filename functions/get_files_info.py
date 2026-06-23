import os
from google.genai import types
from functions.validate_file_and_dir_path import validate_file_and_dir_path, PathType

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)


def get_files_info(working_directory: str, directory: str = ".") -> str:
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    validation_error = validate_file_and_dir_path(
        working_directory, path=directory, type=PathType.DIR
    )

    if validation_error:
        return validation_error

    directory_content = ""
    for item in os.listdir(target_dir):
        file_size = os.path.getsize(os.path.join(target_dir, item))
        is_dir = os.path.isdir(os.path.join(target_dir, item))
        content = f"- {item}: file_size={file_size} bytes, is_dir={is_dir}"
        directory_content = "\n".join([directory_content, content])

    return f"Result for '{directory}' directory:\
          {directory_content}"

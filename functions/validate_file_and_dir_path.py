import os
from enum import Enum

PathType = Enum("PathType", ["DIR", "FILE"])


def validate_file_and_dir_path(
    working_directory: str, path: str, type: PathType
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(working_dir_abs, path))
        valid_target = os.path.commonpath([working_dir_abs, target]) == working_dir_abs

        if not valid_target:
            return f'Error: Cannot list "{path}" as it is outside the permitted working directory'

        match type:
            case PathType.DIR:
                if not os.path.isdir(target):
                    return f'Error: "{path}" is not a directory'
            case PathType.FILE:
                if not os.path.isfile(target):
                    return f'Error: File not found or is not a regular file: "{path}"'
    except RuntimeError as error:
        return f"Error: {str(error)}"

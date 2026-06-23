import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python script in a specified directory relative to the working directory, the script is spawn in a subprocess",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python script file, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="List of arguments to pass to the function, can be empty",
                items=types.Schema(
                    type=types.Type.STRING, description="An string argument"
                ),
            ),
        },
    ),
)


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    working_dir_abs = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs

    if not valid_target:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_path):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if file_path[-3:] != ".py":
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_path]

    if type(args) == list and len(args) > 0:
        command.extend(*args)

    try:
        result = ""
        process = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            check=True,
            timeout=30,
        )

        if process.returncode != 0:
            result = "\n".join(
                [result, f"Process exited with code {process.returncode}"]
            )

        output = process.stdout.strip()
        error = process.stderr.strip()

        if not output and not error:
            result = "\n".join([result, "No output produced"])

        if output:
            result = "\n".join([result, f"STDOUT: {output}"])

        if error:
            result = "\n".join([result, f"STDERR: {error}"])

        return result
    except RuntimeError as error:
        return f"Error: executing Python file: {str(error)}"

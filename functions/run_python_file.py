import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    try:
        abs_path = os.path.abspath(os.path.join(working_directory, file_path))
        if not abs_path.startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif not os.path.exists(abs_path):
            return f'Error: File "{file_path}" not found.'
        elif not file_path.endswith(".py"):
            return f'Error: File "{file_path}" is not a Python file.'

        command = ["python", file_path] + args
        result = subprocess.run(command, capture_output=True, timeout=30, cwd=working_directory)
        return_str = []

        if result.stdout:
            return_str.append(f'STDOUT: {result.stdout}')
        if result.stderr:
            return_str.append(f'STDERR: {result.stderr}')
        if result.returncode != 0:
            return_str.append(f'Process exited with code {result.stderr}')
        if len(return_str) == 0:
            return "No output produced"

        return "\n".join(return_str)

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute a .py file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path of the .py file, relative to the working directory. This is required",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="An array of additional arguments to pass when executing a python file. Optional.",
                items=types.Schema(
                    type=types.Type.STRING,
                    description = "Each argument as a string"
                )
            ),
        },
    ),
)

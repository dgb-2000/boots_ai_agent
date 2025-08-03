import os
from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        abs_path = os.path.abspath(os.path.join(working_directory, file_path))
        if not abs_path.startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        elif not os.path.exists(os.path.dirname(abs_path)):
            os.makedirs(os.path.dirname(abs_path))
        with open(abs_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}", ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write content to a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path, relative to the working directory. If the file does not exist, it is created.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file. If left empty, it will basically delete the contents of the file",
            ),
        },
    ),
)

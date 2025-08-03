import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        abs_path = os.path.abspath(os.path.join(working_directory, directory))
        if not abs_path.startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        elif not os.path.isdir(abs_path):
            return f'Error: "{directory}" is not a directory'
        else:
            files = []
            for item in os.listdir(abs_path):
                file_path = os.path.join(abs_path, item)
                files.append(f"- {item}: file_size={os.path.getsize(file_path)} bytes, is_dir={os.path.isdir(file_path)}")
            return "\n".join(files)
    except Exception as e:
        return f"Error: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

import os
from google.genai import types

def write_file(working_directory, file_path, content):

    abs_dir = os.path.abspath(working_directory)
    norm_path = os.path.normpath(os.path.join(abs_dir, file_path))
    boolean = os.path.commonpath([abs_dir, norm_path]) == abs_dir

    try:
        if not boolean:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(norm_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(norm_path), exist_ok=True)

        with open(norm_path, mode="w") as w:
            w.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="writes the content and length within a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path of the working file",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content within the file",
            ),
        },
        required=["file_path", "content"],
    ),
)

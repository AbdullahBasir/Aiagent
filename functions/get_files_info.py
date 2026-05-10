import os
from google.genai import types

def get_files_info(working_directory, directory="."):

    try:

        abspath = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abspath, directory))
        boolean_target = os.path.commonpath([abspath, target_dir]) == abspath

        

        if not boolean_target:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        lines = []
        for item in os.listdir(target_dir):
            path_item = os.path.join(target_dir, item)
            name, file_size, is_dir = item, os.path.getsize(path_item), os.path.isdir(path_item)
            lines.append(f"- {name}: file_size={file_size} bytes, is_dir={is_dir}")
        return "\n".join(lines)

    except FileNotFoundError:
        return "Error: the file does not exist"
    except Exception as e:
        return f"Error: {e}"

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



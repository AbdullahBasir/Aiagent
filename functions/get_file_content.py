import os

def get_file_content(working_directory, file_path):

    abs_dir_path = os.path.abspath(working_directory)
    abs_norm_path = os.path.normpath(os.path.join(abs_dir_path, file_path))
    boolean = os.path.commonpath([abs_dir_path, abs_norm_path]) == abs_dir_path
    MAX_CHARS = 10000

    try:
        if not boolean:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_norm_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(abs_norm_path, "r") as r:
            content = r.read(MAX_CHARS)
            if r.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                return content
            return content

    except Exception as e:
        return f"Error: {e}"


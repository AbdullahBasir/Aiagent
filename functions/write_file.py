import os

def write_file(working_directory, file_path, content):

    abs_dir = os.path.abspath(working_directory)
    norm_path = os.path.normpath(os.path.join(abs_dir, file_path))
    boolean = os.path.commonpath([abs_dir, norm_path]) == abs_dir

    try:
        if not boolean:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(norm_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        parent = os.path.dirname(norm_path)
        os.makedirs(parent, exist_ok=True)

        with open(norm_path, mode="w") as w:
            w.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"


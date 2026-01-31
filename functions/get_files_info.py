import os

def get_files_info(working_directory, directory="."):

    abspath = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abspath, directory))
    boolean_target = os.path.commonpath([abspath, target_dir]) == abspath

    try:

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



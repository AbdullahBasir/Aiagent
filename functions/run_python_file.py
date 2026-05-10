import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:

        abs_dir = os.path.abspath(working_directory)
        norm_path = os.path.normpath(os.path.join(abs_dir, file_path))
        boolean = os.path.commonpath([abs_dir, norm_path]) == abs_dir

    
        if not boolean:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(norm_path) == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not norm_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", norm_path]

        if args != None:
            command.extend(args)

        run = subprocess.run(command, cwd=abs_dir, capture_output=True, text=True, timeout=30)
        parts = []

        if run.returncode != 0:
            output_string = f"Process exited with code {run.returncode}"
        elif not run.stdout and not run.stderr:
            output_string = "No output produced"
        if run.stdout:
            parts.append("STDOUT: " + run.stdout)
        if run.stderr:
            parts.append("STDERR: " + run.stderr)
        output_string = "\n".join(parts)
        return output_string

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs and returns a string based on the conditions of the subprocess",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path of the file",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional args to pass to the Python file",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="A single argument string",
                ),
            ),
        },
        required=["file_path"],
    ),
)


import os.path
import subprocess


def run_python_file(
            working_directory: str, file_path: str, args: list[str] | None = None
    ) -> str:
        working_dir: str = os.path.abspath(working_directory)
        target_path: str = os.path.normpath(os.path.join(working_dir, file_path))
        valid_path: bool = os.path.commonpath([working_dir, target_path]) == working_dir
        if not valid_path:
            return f"Error: Cannot execute \"{file_path}\" as it is outside the permitted working directory"

        if not os.path.isfile(target_path):
            return f"Error: \"{file_path}\" does not exist or is not a regular file"

        if not target_path.endswith(".py"):
            return f"Error: \"{file_path}\" is not a Python file"

        command: list[str] = ["python", os.path.abspath(target_path)]
        if args is not None:
            command.extend(args)

        completed_process = subprocess.run(command, cwd=working_dir, capture_output=True, text=True, timeout=30)
        output_string: str = ""

        if completed_process.returncode != 0:
            output_string += f"Process exited with code {completed_process.returncode}" + "\n"

        if completed_process.stdout == '' and completed_process.stderr == '':
            output_string += f"No output produced"
        else:
            output_string += f"STDOUT: {completed_process.stdout}"
            output_string += f"STDERR: {completed_process.stderr}"

        return output_string
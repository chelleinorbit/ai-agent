import os.path
from config import CHAR_LIMIT

# JSON Schema
schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads the content of the specified file within the working directory, truncating if the content is too long",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to the file to be read, relative to the working directory (default is the working directory itself)",
                },
            },
            "required": ["file_path",],
        },
    },
}


def get_file_content(working_directory: str, file_path: str) -> str:
    working_dir = os.path.abspath(working_directory)
    file_path = os.path.normpath(os.path.join(working_dir, file_path))
    valid_path = os.path.commonpath([working_dir, file_path]) == working_dir
    if not valid_path:
        return f"Error: Cannot read \"{file_path}\" as it is outside the permitted working directory"
    if not os.path.isfile(file_path):
        return f"Error: File not found or is not a regular file: \"{file_path}\""

    with open(file_path, "r") as f:
        file_content = f.read(CHAR_LIMIT)
        if f.read(1):
            file_content += f"[...File \"{file_path}\" truncated at {CHAR_LIMIT} characters]"
        return file_content

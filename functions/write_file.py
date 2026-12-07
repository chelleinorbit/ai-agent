import os.path

# JSON Schema
schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes the given content to a specified file and if the specified file doesn't currently exist, then a brand new file will be created with the name of the specified file and then write the specified content to that file.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to be written in or to be created and then written in, relative to the working directory (default is the working directory itself)",
                },
                "content": {
                    "type": "string",
                    "description": "String to write to the given file path"
                },
            },
            "required": ["file_path", "content"]
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    working_dir: str = os.path.abspath(working_directory)
    file_path = os.path.normpath(os.path.join(working_dir, file_path))
    valid_path: bool = os.path.commonpath([working_dir, file_path]) == working_dir
    if not valid_path:
        return f"Error: Cannot write to \"{file_path}\" as it is outside the permitted working directory"
    if os.path.isdir(file_path):
        return f"Error: Cannot write to \"{file_path}\" as it is a directory"

    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, mode='w') as f:
        f.write(content)
        return f"Successfully wrote to \"{file_path}\" ({len(content)} characters written)"

from functions.get_file_content import get_file_content
working_dir = "calculator"
file_paths = ["lorem.txt", "main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"]

for path in file_paths:
    result = get_file_content(working_dir, path)
    print(
        get_file_content(working_dir, path),
        "\n",
        f"{path} length: {len(result)}",
        "\n",
        f"{path} truncated: {'truncated' in result}"
    )
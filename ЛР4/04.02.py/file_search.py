import os
import json


def find_files_by_extension(path, extension):
    files = []

    for root, dirs, filenames in os.walk(path):
        for name in filenames:
            if name.endswith(extension):
                files.append(os.path.join(root, name))

    return files


def get_directory_size(path):
    total_size = 0

    for root, dirs, filenames in os.walk(path):
        for name in filenames:
            file_path = os.path.join(root, name)
            total_size += os.path.getsize(file_path)

    return total_size


def save_result_to_json(data, filename="result.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

from file_search import find_files_by_extension, get_directory_size, save_result_to_json

path = "."          # текущая папка
extension = ".py"   # ищем файлы Python

files = find_files_by_extension(path, extension)
size = get_directory_size(path)

result = {
    "path": path,
    "extension": extension,
    "found_files": files,
    "files_count": len(files),
    "directory_size_bytes": size
}

save_result_to_json(result)

print("Результаты сохранены в result.json")


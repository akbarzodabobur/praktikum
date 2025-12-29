from contextlib import contextmanager

@contextmanager
def safe_open(filename, mode="r", encoding="utf-8"):
    try:
        file = open(filename, mode, encoding=encoding)
    except FileNotFoundError:
        file = open(filename, "w+", encoding=encoding)
    try:
        yield file
    finally:
        file.close()

with safe_open("test.txt")  as f:
    print("файл успешно открыт")


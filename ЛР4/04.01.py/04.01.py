class safe_open:
    def __init__(self, filename):
        self.filename = filename
        self.file = None

    def __enter__(self):
        try:
            self.file = open(self.filename, "r", encoding="utf-8")
        except FileNotFoundError:
            self.file = open(self.filename, "w", encoding="utf-8")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()
with safe_open("test.txt") as f:
    text = f.read()
    print("Содержимое файла:")
    print(text)
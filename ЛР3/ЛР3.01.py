# Пример входных данных — сообщения об ошибках.
# В реальной задаче это может быть список, считанный из файла.
errors = [
    "SyntaxError: invalid syntax",
    "TypeError: unsupported operand type(s)",
    "NameError: name 'x' is not defined",
    "IndentationError: unexpected indent",
    "SyntaxError: missing parenthesis",
    "TypeError: can only concatenate str",
    "NameError: variable not defined"
]
# -------------------------------------------
# 1. САМЫЕ ЧАСТЫЕ ТИПЫ ОШИБОК
# -------------------------------------------
# Тип ошибки — это первое слово до двоеточия, пример: "SyntaxError"
error_types = []
for msg in errors:
    error_type = msg.split(":")[0]
    error_types.append(error_type)
# Подсчёт частот
from collections import Counter
type_counts = Counter(error_types)
print("Частые типы ошибок:")
for err_type, count in type_counts.most_common():
    print(err_type, "—", count)
# -------------------------------------------
# 2. РЕЙТИНГ СЛОВ, ВСТРЕЧАЮЩИХСЯ В ОШИБКАХ
# -------------------------------------------
words = []
for msg in errors:
    # Приводим к нижнему регистру и разбиваем на слова
    for w in msg.lower().replace(":", "").split():
        words.append(w)
word_counts = Counter(words)
print("\nРейтинг слов (топ-10):")
for word, count in word_counts.most_common(10):
    print(word, "—", count)
# -------------------------------------------
# 3. ОПРЕДЕЛЕНИЕ ОШИБОК НОВИЧКОВ
# -------------------------------------------
# Наши правила (можно менять):
# Новичковые ошибки — SyntaxError, IndentationError, NameError
newbie_rules = {"syntaxerror", "indentationerror", "nameerror"}
newbie_errors = []
for msg in errors:
    err_type = msg.split(":")[0].lower()
    if err_type in newbie_rules:
        newbie_errors.append(msg)
print("\nОшибки, характерные для новичков:")
for e in newbie_errors:
    print("-", e)

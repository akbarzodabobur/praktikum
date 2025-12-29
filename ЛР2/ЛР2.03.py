s = "I love Python"
table = [[w, len(w), w.lower(), w.upper()] for w in s.split()]
print(table)

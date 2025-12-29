def linear_search(servers, name):
    for server, response in servers:
        if server == name:
            return response
    return None

servers = [
    ("alpha", 30),
    ("beta", 10),
    ("gamma", 20)
]
name = "beta"
print(linear_search(servers, "beta"))


import bisect

names = [s[0] for s in by_name]

index = bisect.bisect_left(names, "beta")

if index < len(names) and names[index] == "beta":
    print(by_name[index][1])
else:
    print("Не найдено")

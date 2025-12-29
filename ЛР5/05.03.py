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

print(linear_search(servers, "beta"))

# C
users = [
    {"name": "Arjun", "city": "Hyderabad"},
    {"name": "Meena", "city": "Chennai"},
    {"name": "Kiran", "city": "Pune"},
]

# R
print(users)

# C
users.append({"name": "Divya", "city": "Mumbai"})

# R
print(users)

# R
for user in users:
    print(user["name"])

# U
users[1]["city"] = "Bengaluru"

# R
print(users)

# D
del users[0]

# R
print(users)
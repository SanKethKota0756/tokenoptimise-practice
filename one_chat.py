# C
chat = {
    "topic": "Refund",
    "tokens": 2000,
    "agent": "Ramya",
}

# R
print(chat)

# C
chat["status"] = "open"

# R
print(chat)

# U
chat["tokens"] = 2500

# R
print(chat)

# D
del chat["agent"]

# R
print(chat)

# C
chat["Topic"] = "Payment"

# R
print(chat)
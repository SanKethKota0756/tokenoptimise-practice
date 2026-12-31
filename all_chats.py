chats = [
    {"topic": "Refund", "tokens": 2000, "status": "open"},
    {"topic": "Invoice", "tokens": 1500, "status": "closed"},
    {"topic": "Login", "tokens": 500, "status": "open"},
    {"topic": "Delay", "tokens": 800, "status": "open"},
    {"topic": "Address", "tokens": 600, "status": "closed"},
    {"topic": "Payment", "tokens": 900, "status": "open"},
]

for chat in chats:
    print(chat["topic"], chat["tokens"])
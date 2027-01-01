# C
topics = ["Refund", "Invoice", "Login"]
# R
print(topics)

# C
topics.append("Delay")
# R
print(topics)

# C
topics.insert(2, "Address")
# R
print(topics)

# U
topics[0] = "Payment"
# R
print(topics)

# D
del topics[1]
# R
print(topics)
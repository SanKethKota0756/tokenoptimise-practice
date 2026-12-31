logged_user = "pavan"
owner = "sanketh"

# Version 1: if and else
if logged_user == owner:
    print("Show the Edit button")
else:
    print("Hide the Edit button")

# Version 2: ternary (one line)
message = "Show the Edit button" if logged_user == owner else "Hide the Edit button"
print(message)
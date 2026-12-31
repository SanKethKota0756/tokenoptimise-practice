saved_user = "client_admin"
saved_password = "practice123"

user_name = "client_admin"
password = "practice123"
tries = 5

if tries >= 5:
    print("Too many tries. Wait 30 minutes")
elif user_name == saved_user and password == saved_password:
    print("Open the dashboard")
else:
    print("Wrong user name or password")
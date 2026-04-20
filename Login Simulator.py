def login():
   
    user_data = {
        "username": "venon M",
        "password": "2020"
    }

    print("Login system")

    username = input("Enter username: ")
    password = input("Enter password: ")

    
    if username == user_data["username"] and password == user_data["password"]:
        print("Login successful")
    else:
        print("Wrong password or username ")
        print("failed to login")


login()
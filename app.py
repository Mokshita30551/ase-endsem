def login(username, password):

    if username == "admin" and password == "12345":
        return "Login Successful"

    return "Invalid Credentials"


username = input("Enter username: ")
password = input("Enter password: ")

print(login(username, password))
users = [
    {
        "username": "admin",
        "password": "admin123"
        
    }
]

def authenticate(users, username, password):
    for user in users:
        if user["username"] == username and user["password"] == password:
            return True
    return False

def login(users):
    username = input("Username: ")
    password = input("Password: ")
    if authenticate(users, username, password):
        print("Login successful!")
        return True
    else:
        print("Invalid credentials.")
        return False

print(users)
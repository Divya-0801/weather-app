import json
import os

USER_DB_FILE = "users.json"

def _load_users():
    if not os.path.exists(USER_DB_FILE):
        return {}
    try:
        with open(USER_DB_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def _save_users(users):
    with open(USER_DB_FILE, "w") as f:
        json.dump(users, f, indent=4)

def login(username, password):
    users = _load_users()
    if username in users and users[username]["password"] == password:
        return True, "Login successful"
    return False, "Invalid username or password"

def signup(username, email, password):
    users = _load_users()
    if username in users:
        return False, "Username already exists"
    
    # Check if email is used (simple check)
    for user_data in users.values():
        if user_data.get("email") == email:
            return False, "Email already registered"

    users[username] = {
        "email": email,
        "password": password
    }
    _save_users(users)
    return True, "Signup successful"

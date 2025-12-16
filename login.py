from storage import load_data, save_data

USER_FILE = "users.json"

def register_user(username, password):
    users = load_data(USER_FILE)
    if username in users:
        return False
    users[username] = password
    save_data(USER_FILE, users)
    return True

def login_user(username, password):
    users = load_data(USER_FILE)
    return username in users and users[username] == password

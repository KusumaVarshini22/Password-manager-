import os, json
from cryptography.fernet import Fernet

KEY_FILE = "key.key"
DATA_FILE = "passwords.json"

def load_key():
    if os.path.exists(KEY_FILE):
        return open(KEY_FILE, "rb").read()
    key = Fernet.generate_key()
    open(KEY_FILE, "wb").write(key)
    return key

KEY = load_key()
cipher = Fernet(KEY)

def load_data():
    return json.load(open(DATA_FILE)) if os.path.exists(DATA_FILE) else {}

def save_data(d):
    json.dump(d, open(DATA_FILE, "w"), indent=4)

def add():
    site = input("Website: ")
    user = input("Username: ")
    pwd = input("Password: ")
    data = load_data()
    data[site] = {"username": user, "password": cipher.encrypt(pwd.encode()).decode()}
    save_data(data)
    print("Saved!")

def view():
    data = load_data()
    for site, info in data.items():
        print(site, info["username"], cipher.decrypt(info["password"].encode()).decode())

while True:
    print("\n1.Add 2.View 3.Exit")
    ch = input("Choose: ")
    if ch=="1": add()
    elif ch=="2": view()
    elif ch=="3": break

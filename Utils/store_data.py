import sqlite3
from cryptography.fernet import Fernet

conn = sqlite3.connect("Utils/credentials.db")
cursor = conn.cursor()

with open("Utils/secret.key", "rb") as file:
    key = file.read()
cipher = Fernet(key)

cursor.execute("""
CREATE TABLE IF NOT EXISTS Details (
    service TEXT,
    username TEXT,
    password TEXT
)
""")

def store_credentials(service, username, password):
    hashed_password = cipher.encrypt(password.encode())
    cursor.execute("""
INSERT INTO Details(service, username, password)
VALUES(?,?,?)
""", (service, username, hashed_password))
    conn.commit()
    return "Store successful.."



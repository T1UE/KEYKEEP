import sqlite3
# from store_data import cipher
from cryptography.fernet import Fernet

conn = sqlite3.connect("Utils/credentials.db")
cursor = conn.cursor()
# key = Fernet.generate_key()
# cipher = Fernet(key)
with open("Utils/secret.key", "rb") as file:
    key = file.read()
cipher = Fernet(key)

def show_credentials():
    cursor.execute("""
    SELECT * FROM Details""")
    data = cursor.fetchall()
    if not data:
        return "No credentials found."

    output = []

    output.append("=" * 65)
    output.append(f"{'SERVICE':<20} {'USERNAME':<20} {'PASSWORD':<20}")
    output.append("=" * 65)

    for service, username, password in data:
        decoded_pass = cipher.decrypt(password).decode()
        output.append(f"{service:<20} {username:<20} {decoded_pass:<20}")

    output.append("=" * 65)

    return "\n".join(output)
show_credentials()




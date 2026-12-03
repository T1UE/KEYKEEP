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

import shutil
import textwrap

def show_credentials():
    cursor.execute("SELECT * FROM Details")
    data = cursor.fetchall()

    if not data:
        return "No credentials found."

    # Get terminal width dynamically
    terminal_width = shutil.get_terminal_size().columns

    # Column headers
    headers = ["SERVICE", "USERNAME", "PASSWORD"]

    # Calculate available width
    col_width = max(8, (terminal_width - 10) // 3)

    output = []

    output.append(
        f"{headers[0]:<{col_width}} | "
        f"{headers[1]:<{col_width}} | "
        f"{headers[2]:<{col_width}}"
    )

    output.append("-" * (terminal_width))

    for service, username, password in data:

        decoded_pass = cipher.decrypt(password).decode()

        values = [service, username, decoded_pass]

        # Wrap long values
        wrapped = [
            textwrap.wrap(
                str(value),
                width=col_width,
                break_long_words=True,
                break_on_hyphens=False
            ) or [""]
            for value in values
        ]

        # Print each row over multiple lines if necessary
        max_lines = max(len(col) for col in wrapped)

        for i in range(max_lines):
            row = [
                wrapped[j][i] if i < len(wrapped[j]) else ""
                for j in range(3)
            ]

            output.append(
                f"{row[0]:<{col_width}} | "
                f"{row[1]:<{col_width}} | "
                f"{row[2]:<{col_width}}"
            )

        output.append("-" * terminal_width)

    return "\n".join(output)




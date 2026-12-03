# from show_data import show_credentials
import zlib
from cryptography.fernet import Fernet
import sqlite3
import json
import base64
from rich import print

conn = sqlite3.connect("Utils/credentials.db")
cursor = conn.cursor()


with open("Utils/secret.key", "rb") as file:
    key = file.read()
cipher = Fernet(key)

# cursor.execute("""
#     SELECT * FROM Details""")
# data = cursor.fetchall()

def generate_recovery_capsule():
    cursor.execute("""
    SELECT * FROM Details""")
    data = cursor.fetchall()
    safe_data = [
        tuple(
            base64.b64encode(value).decode("utf-8")
            if isinstance(value, bytes) else value
            for value in row
        )
        for row in data
    ]
    raw_data = json.dumps(safe_data, separators=(",", ":")).encode()
    compressed = zlib.compress(raw_data, level=9)
    recovery_capsule = cipher.encrypt(compressed)

    return recovery_capsule.decode()

def decode_recovery_capsule():
    try:
        print("[bold green][?] [bold cyan]Recovery Capsule : ", end="")
        recovery_capsule = input()
        capsule_bytes = recovery_capsule.encode()
        decrypted = cipher.decrypt(capsule_bytes)
        decompressed = zlib.decompress(decrypted)
        restored_data = json.loads(decompressed)
        decoded_data = [
        (service, username, base64.b64decode(password))
        for service, username, password in restored_data

    ]
        cursor.executemany("""
                    INSERT INTO Details (service, username, password)
                    VALUES (?, ?, ?)
                """, decoded_data)
        conn.commit()
        return "restored successfully.."
    except:
        return "Invalid capsule/ cannot restore" 


import qrcode
def display_recovery_qr(capsule):
    try:
        qr = qrcode.QRCode(
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=1,
            border=2
        )

        qr.add_data(capsule)
        qr.make(fit=True)

        print("\n╔══════════════════════════════════╗")
        print("║         KEYKEEP BACKUP           ║")
        print("╠══════════════════════════════════╣")
        print("║                                  ║")

        qr.print_ascii(invert=True)

        print("║                                  ║")
        print("╠══════════════════════════════════╣")
        print("║  Status    : Generated           ║")
        print("║  This QR contain Recovery Capsule║")
        print("║  Scan or screenshot this code.   ║")
        print("║  Keep it somewhere safe.         ║")
        print("╚══════════════════════════════════╝")

        print("[bold red][+] [bold cyan]OR copy this and save somewhere : ", capsule)
    except:
        print("[bold red][!] [bold green]QR failed to generate, save this recovery capsule : ", capsule)
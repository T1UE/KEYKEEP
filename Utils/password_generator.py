import secrets
import string

CHARACTERS = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"

def generate_password(length=25):
    return ''.join(
        secrets.choice(CHARACTERS)
        for _ in range(length)
    )


#!/data/data/com.termux/files/usr/bin/bash

echo "[+] Updating Termux..."
pkg update -y && pkg upgrade -y

echo "[+] Installing system packages..."
pkg install python sqlite clang make cmake pkg-config libffi argon2 python-cryptography -y

echo "[+] Updating pip tools..."
python -m pip install -U pip setuptools wheel cffi

echo "[+] Installing Python packages..."
python -m pip install --no-cache-dir argon2-cffi

echo "[+] Checking installations..."
python -c "import sqlite3; from argon2 import PasswordHasher; from cryptography.fernet import Fernet; print('All dependencies working!')"

echo "[+] KEYKEEP setup complete!"

pip install qrcode

pip install rich
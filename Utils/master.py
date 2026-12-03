import sqlite3
from argon2 import PasswordHasher
from rich import print

conn = sqlite3.connect("Utils/master_password.db")
cursor = conn.cursor()
ph = PasswordHasher()

cursor.execute("""
CREATE TABLE IF NOT EXISTS MasterKey (
    master_pass TEXT
)
""")

def check_if_exist():
    cursor.execute("SELECT * FROM MasterKey")

    if cursor.fetchone():
        return "Master Password already exists! Run the script again."
    else:
        print("[bold red][+] [bold yellow]Create a master password : ", end="")
        master = input()
        global hashed_master
        hashed_master = ph.hash(master)
    
        cursor.execute(f"""
        INSERT INTO MasterKey(master_pass) VALUES(?)""", (hashed_master,))
        conn.commit()
        return "Master password setup successful...Run the script again"

def master_check(user_pass):
    try:
        cursor.execute("SELECT master_pass FROM MasterKey LIMIT 1")
        row = cursor.fetchone()
        hashed_pass = row[0]
    except:
        print("[bold][!] First set up master password to continue..")
        exit()
    try:
        ph.verify(hashed_pass, user_pass)
        return "correct pass"
    except:
        return "wrong password"

# cursor.execute("SELECT * FROM MasterKey")

# print(cursor.fetchall())

# conn.close()
# if __name__ == "__main__":
    # master_check("dljhudy")





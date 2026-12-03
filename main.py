from Utils.master import check_if_exist, master_check
from Utils.store_data import store_credentials
from Utils.show_data import show_credentials
from Utils.recover import generate_recovery_capsule, decode_recovery_capsule, display_recovery_qr
import subprocess
from Utils.password_generator import generate_password
from rich import print

class KeyKeep:
    def __init__(self):
        subprocess.run(["bash", "Utils/logo.sh"])
        subprocess.run(["bash", "Utils/first_choice.sh"])
        print("[bold green][?] [bold cyan]Choose an option : ", end="")
        user_choice1 = int(input())
        subprocess.run(["clear"])
        if user_choice1 == 0:
            response = check_if_exist()
            print(f"[bold red][!] [bold green]{response}")
            exit()
        elif user_choice1 == 1:
            pass
        elif user_choice1 == 2:
            print("Feature comming soon (report bug)")
            exit()
        elif user_choice1  == 4:
            subprocess.run(["bash", "Utils/tos.sh"])
            exit()
        elif user_choice1 == 3:
            subprocess.run(["bash", "Utils/third_choice.sh"])
            print("[bold green][?] [bold cyan]Choose an option : ", end="")
            user_choice3 = int(input())
            if user_choice3 == 0:
                res = decode_recovery_capsule()
                print(f"[bold magenta][-] [bold cyan]{res}")
                exit()
            elif user_choice3 == 1:
                res = generate_recovery_capsule()
                display_recovery_qr(res)
                exit()
            else:
                print("[bold red][!] [bold magenta]Invalid option.")
                exit()
        else:
            print("[bold red][!] [bold magenta]Invalid option.")
            exit()

            
    def master_verify(self):
        print("[bold red][?] [bold yellow]Enter MASTER PASSWORD to unlock : ", end="")
        userpass = input()
        response = master_check(userpass)
        if response == "correct pass":
            print("[bold yellow][!] [bold green]Entering into vault..")
            self.vault()
        else:
            print("[bold red][-] [bold red]Wrong Master password, try again...")
            exit()

    def vault(self):
        subprocess.run(["bash", "Utils/vault_logo.sh"])
        subprocess.run(["bash", "Utils/second_choice.sh"])
        print("[bold green][?] [bold cyan]Choose an option : ", end="")
        user_choice2 = int(input())
        if user_choice2 == 0:
            subprocess.run(["clear"])
            self.store_data()
        elif user_choice2 == 1:
            subprocess.run(["clear"])
            self.show_data()
        elif user_choice2 == 2:
            subprocess.run(["clear"])
            res = generate_password()
            print(f"[bold][+][bold green]Password Generated (copy this) : [bold white]{res}")
        elif user_choice2 == 4:
            exit()
        elif user_choice2 == 3:
            subprocess.run(["bash", "start.sh"])
        else:
            subprocess.run(["clear"])
            print("[bold red][!] [bold magenta]Invalid option.")
            exit()

    def store_data(self):
        print("[bold][+] [bold blue]Enter Service : ", end="")
        self.service = input()
        print("[bold][+] [bold blue]Enter Username/id : ", end="")
        self.username = input()
        print("[bold][+] [bold blue]Enter Password : ", end="")
        self.password = input()
        store_credentials(self.service, self.username, self.password)

    def show_data(self):
        result = show_credentials()
        print(result)


run = KeyKeep()
run.master_verify()

while True:
    print("[bold magenta][+] [bold cyan]Done..")
    print("[bold yellow][?] [bold cyan]Back to vault (y/n)", end="")
    choice = input()
    if choice == "y":
        run.vault()
    else:
        exit()
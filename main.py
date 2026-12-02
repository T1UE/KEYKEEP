from Utils.master import check_if_exist, master_check
from Utils.store_data import store_credentials
from Utils.show_data import show_credentials
from Utils.recover import generate_recovery_capsule, decode_recovery_capsule, display_recovery_qr
import subprocess

class KeyKeep:
    def __init__(self):
        subprocess.run(["bash", "Utils/first_choice.sh"])
        user_choice1 = int(input("Choose an option : "))
        subprocess.run(["clear"])
        if user_choice1 == 0:
            response = check_if_exist()
            print(response)
        elif user_choice1 == 1:
            pass
        elif user_choice1 == 2:
            print("Feature comming soon (report bug)")
            exit()
        elif user_choice1 == 3:
            subprocess.run(["bash", "Utils/third_choice.sh"])
            user_choice3 = int(input('Choose an option : '))
            if user_choice3 == 0:
                res = decode_recovery_capsule()
                print(res)
            elif user_choice3 == 1:
                res = generate_recovery_capsule()
                print(res)
                display_recovery_qr(res)
                exit()
            else:
                print("inavlid choice")
                exit()
        else:
            print("Invalid choice!")

            
    def master_verify(self):
        userpass = input("Enter master password to unlock : ")
        response = master_check(userpass)
        if response == "correct pass":
            print("Entering into vault..")
            self.vault()
        else:
            print("Wrong Master password, try again...")
            exit()

    def vault(self):
        subprocess.run(["bash", "Utils/second_choice.sh"])
        user_choice2 = int(input("Choose an option : "))
        if user_choice2 == 0:
            subprocess.run(["clear"])
            self.store_data()
        elif user_choice2 == 1:
            subprocess.run(["clear"])
            self.show_data()
        else:
            subprocess.run(["clear"])
            print("Invalid option.")
            exit()

    def store_data(self):
        self.service = input("Enter Service : ")
        self.username = input("Enter Username/id : ")
        self.password = input("Enter Password : ")
        store_credentials(self.service, self.username, self.password)

    def show_data(self):
        result = show_credentials()
        print(result)




run = KeyKeep()
run.master_verify()

while True:
    choice = input("Continue (y/n)")
    if choice == "y":
        run.vault()
    else:
        exit()
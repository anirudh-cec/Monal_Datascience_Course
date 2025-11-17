import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from login.login import Login
from signup.signup import Signup

def Login_sign_up():
    inp = input("Do you want to login or signup? ").strip().lower()
    if inp == "login":
        username = input("Please enter username: ")
        password = input("Please enter password: ")
        login = Login(username, password)
        login.verify_login()
    elif inp == "signup":
        username = input("Please enter username: ")
        password = input("Please enter password: ")
        signup = Signup(username, password)
        signup.signup_user()
    else:
        print("Invalid option. Please choose 'login' or 'signup'.")

if __name__ == "__main__":
    Login_sign_up()


from login.login import Login
from signup.signup import Signup
def Login_sign_up():
    
    
    inp = input("Do you want to login or signup")
    if inp == "login":
        username = input("please enter username")
        login = Login(username)
        login.verify_login()
    elif inp == "signup":
        username = input("please enter username")
        password = input("please enter password")
        signup = Signup(username,password)
        signup.signup_user()


Login_sign_up()


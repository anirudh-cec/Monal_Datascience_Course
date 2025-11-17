from userinfo.user_info import UserLoginInfo
class Login():
    def __init__(self,username,password):
        self.username = username
        self.password = password

    def verify_login(self):
        userinfo = UserLoginInfo()
        if userinfo.get_details(self.username):
            print(input("Please write a post"))
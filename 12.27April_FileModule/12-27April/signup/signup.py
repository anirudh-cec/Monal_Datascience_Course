from userinfo.user_info import UserLoginInfo
class Signup():
    def __init__(self,username,password):
        self.username = username
        self.password = password

    def signup_user(self):
        userinfo = UserLoginInfo()
        userinfo.set_details(self.username,self.password)
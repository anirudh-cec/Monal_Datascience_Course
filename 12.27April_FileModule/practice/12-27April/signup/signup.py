class Signup():
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def signup_user(self):
        from userinfo.user_info import UserLoginInfo
        userinfo = UserLoginInfo(self.username,self.password)
        userinfo.set_details(self.username, self.password)
        print(f"User '{self.username}' signed up successfully.")
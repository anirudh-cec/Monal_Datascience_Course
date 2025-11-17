from userinfo.user_info import UserLoginInfo
class Login():
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def verify_login(self):
        
        userinfo = UserLoginInfo(self.username, self.password)
        if userinfo.get_details(self.username):
            print(f"Welcome, {self.username}! Please write a post:")
            post = input()
            print(f"Your post: {post}")
        else:
            print("Invalid username or password.")
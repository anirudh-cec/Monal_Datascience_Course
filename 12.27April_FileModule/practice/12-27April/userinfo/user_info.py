class UserLoginInfo():
    def __init__(self,username,password):
        self.login_info ={
            username : password
        }
    def get_details(self,username):
        if username in self.login_info:
            return True
        else :
            return False
        
    def set_details(self,username,password):
        self.login_info[username] = password
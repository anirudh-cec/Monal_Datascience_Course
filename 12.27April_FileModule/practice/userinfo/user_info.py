class UserLoginInfo():
    # Persistent storage for all users
    login_info = {}

    def __init__(self):
        pass

    def get_details(self, username, password):
        # Check if username exists and password matches
        return self.login_info.get(username) == password

    def set_details(self, username, password):
        self.login_info[username] = password 
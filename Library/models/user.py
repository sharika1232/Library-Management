# create user class

class User:
    def __init__(self,userid:int,email:str,password:str,username:str):
        self.userid = userid
        self.email = email
        self.password = password
        self.name = name
        self.role = 'user'
        self.is_active = False

    # display user details
    def display_details(self):
        user = {}
        user["userid"] = self.userid
        user["email"] = self.email 
        user["name"] = self.name
        user['role'] = self.role
        #user["is_active"] =self.is_active
        return user

    # can manage books
    def manage_books(self):
        return False
    
    # login check password
    def login_auth(self,password):
        return self.password == password
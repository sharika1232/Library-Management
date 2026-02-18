# import user class
from library.models.user import User   
from .user import User          #  [. means current repository]

# create admin class
class Admin(User):
    def __init__(self,userid,password,email,name):
        super().__init__(userid,password,email,name)
        self.role = "Admin"

    #manage books
    def manager_books(self):
        return True
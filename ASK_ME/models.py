class Qusentin:
    def __init__(self,question_id=-1,parent_id=-1,from_user=-1,to_user=-1,question=""):
        self.question_id=question_id
        self.parent_id=parent_id
        self.from_user=from_user
        self.to_user=to_user
        self.question=question
        
    @classmethod
    def from_line(cls,line):
        pass
    def to_line(self):
        pass

class User:
    def __init__(self,user_name="",password="",name="",email="",allow_anonymous=1):
        self.user_name=user_name
        self.password=password
        self.name=name
        self.email=email
        self.allow_anonymous=allow_anonymous
    user_id=0
    def increase(self):
        User.user_id += 1     

    @classmethod
    def from_line(cls,line):
        pass
    def to_line(self):
        pass
    
        
import os
from models import User ,Qusentin
from utils import read_file_lines , write_file_lines , input_int , spilt_string

#Base folder = project1/askme/
BASE_DIR=os.path.dirname(os.path.abspath(__file__))
DATA_DIR=os.path.join(BASE_DIR,"..","data")

class UsersManager:
    def __init__(self,filepath=None):
        self.filepath=filepath
        self.users=[]
    def load(self):
        lines=read_file_lines(self.filepath)
        for line in lines:
            user_data=spilt_string(line,',')
            self.users.append(user_data)
    def save_user(self,user):
        user=User()
    def list_users(self):
        pass

class QuestionsManager:
    def __init__(self,filepath=None):
        self.filepath=filepath
    def load(self):
        pass
    def save(self):
        pass
    def print_to_questions(self,user: User):
        pass
    def print_from_questions(self,from_user: User,users_manager):
        pass
    def ask_question(self,from_user:User,users_manager):
        pass
    def answer_question(self,user:User):
        pass
    def delete_question(self,user:User):
        pass
    def list_feed(self):
        pass
import getpass
from utils import show_menu , spilt_string
from models import User , Qusentin
from managers import UsersManager , QuestionsManager

def main():
    print("Welcome to AskMe App!")
    users_manager=UsersManager(filepath="ASKME/users.txt")
    questions_manager=QuestionsManager(filepath="ASKME/questions.txt")
    users_manager.load()
    questions_manager.load()

    menu1=["1: Login","2. Sign Up"]
    menu2=["1: Print Questions To Me","2: Print Questions From Me",
                     "3: Answer Question","4: Delete Question","5: Ask Question",
                     "6: List System Users","7: Feed","8: Logout"]
    while True:
        print("Menu:")
        show_menu(menu1)
        choice_input1=input("Enter number in range 1 - 2: ")
        while choice_input1!="1" and choice_input1!="2":
            print("ERROR: invalid number...Try again")
            choice_input1=input("Enter number in range 1 - 2: ")
        if choice_input1=="1":
            print("Menu:")
            show_menu(menu2)
            choice_input2=input("Enter number in range 1 - 8: ")
            while choice_input2!="1" and choice_input2!="2" and choice_input2!="3" and choice_input2!="4" and choice_input2!="5" and choice_input2!="6" and choice_input2!="7" and choice_input2!="8":
                print("ERROR: invalid number...Try again")
                choice_input2=input("Enter number in range 1 - 8: ")
            
            if choice_input2=="1":
                questions_manager.list_questions_to_me()
            elif choice_input2=="2":
                questions_manager.list_questions_from_me()
            elif choice_input2=="3":
                i3=input("Enter question ID or -1 to cancel:")
                if i3!=-1:
                    questions_manager.answer_question(i3)
            elif choice_input2=="4":
                i4=input("Enter question ID or -1 to cancel:")
                if i4!=-1:
                    questions_manager.delete_question(i4)
            elif choice_input2=="5":
                i5=input("Enter question ID or -1 to cancel:")
                if i5!=-1:
                    if allow_anonymous==1:
                        print("Note: Anonymous questions are not allowed to this user.")
                    ii5=input("For thread question: Enter question ID or -1 for new question:")
                    if ii5==-1:
                        question=input("Enter question text:")
                        questions_manager.ask_question(question)

            elif choice_input2=="6":
                users_manager.list_users()
            elif choice_input2=="7":
                questions_manager.list_feed()
            elif choice_input2=="8":
                break
            
        elif choice_input1=="2":
            user_name=input("Enter user name. (No spaces): ")
            password=input("Enter password: ")
            name=input("Enter name: ")
            email=input("Enter email: ")
            allow_anonymous=input("Allow anonymous questions?: (0 or 1)")
            user=User(user_name,password,name,email,allow_anonymous)
            user.increase()
            users_manager.save_user(user)
        #return -1   
            


if __name__=="__main__":
    main()
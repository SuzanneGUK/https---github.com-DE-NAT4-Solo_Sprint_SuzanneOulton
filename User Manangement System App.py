#User Manangement System App

import csv
import os
#containers for the users
active_user_list=[]
disabled_user_list=[]
#a test to get me going!
print(f"Hello, Welcome to the User Management System!")

#Display menu
def display_menu():
    print("\n User Management ")
    print("1: Add User")
    print("2. View All Users")
    print("3. Enable/Disable Users")
    print("0. Exit App")

#function to call the display menu and request user input.  This would return a string so the input is converted to an integer in order to relate to the Display Menu
def interface():
    display_menu()
    userInput = int(input("Select the option above: "))
#based on the input value the match function circles through the cases and when it gets a match it runs the command and only if the match is True for choice 0 to Exit the App will it finish.  It is now in a loop.
    match userInput:
        case 0:
            print("Exiting...")
            return True
        #if 1 is selected the add_user function is called
        case 1:
            #print(f'not implemented yet')
            add_user()
        #if 2 is selected the view_users is called
        case 2:
            #print(f'not implemented yet')
            view_users()
        #if 3 is selected - this needs to be defined!
        case 3:
            change_user_status()
            #print(f'not implemented yet')
        #if the input is not recognised, the input is requested again
        case _:                                             
            print("Invalid menu choice")
            print(userInput)
    return False
        
#this is the function to add a user
def add_user():
    username = input('Please enter new user name:' )
    #this tells the program to append the inputted name to the active_user_list and display to confirm
    if username:
        active_user_list.append(username)
        print(f"User '{username}' added to active users.")
    else:
        print("Username cannot be empty")

def view_users():
    print(f'Active Users')
    print(active_user_list)
    print(f"Disabled Users:")
    print(disabled_user_list)

#function to disable or enable users
def change_user_status():
    username = input("Select a user: ")
    if username in active_user_list:
        active_user_list.remove(username)
        disabled_user_list.append(username)
    elif username in disabled_user_list:
        disabled_user_list.remove(username)
        active_user_list.append(username)
    else:
        print(f'Username does not exist')


#this function manages the loop by creating a boolean variable which if false means the program will stop
def main() -> None:
    exit = False
    while exit == False:
        exit = interface()
  

if __name__ == "__main__":
        main()











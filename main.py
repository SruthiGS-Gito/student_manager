# Entry point of the app

def main():
    # To collect and save student details 
    # students = []
    status = True
    while True:
        print("======MENU======")
        print("1. Add Student")
        print("2. Add Scholarship Student")
        print("3. View all student")
        print("4. Exit")
        
        user_choice = input("Enter your choice : ")
        
        if (user_choice == "1"):
            ## Methods to add student
            print("Student added successfully")
        elif (user_choice == "2"):
            ## Methods to add scholarship students
            print("Scholarship student added successfully")
        elif(user_choice == "3"):
            ## Display entries in "students"
            print("********************************************")
        elif(user_choice == "4"):
            status = False
            break # To break/stop/to exit from the loop, and if proper exit condition is not specified 
        else:
            print("Please select a valid choice")
                    
# To initialize a python project
if __name__ == "__main__": # "__main__" is a string, and we're checking 
    main() 
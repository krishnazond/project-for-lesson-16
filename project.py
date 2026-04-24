def shutdown(answer):
    if answer == "Yes":
        print("Shutting down")
    elif answer == "No":
        print("Abort shut down")
    else:
        print("Sorry")

user_input = input("Enter your choice: ")
shutdown(user_input)
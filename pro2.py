
booking = {}
user_input = "Hello"

while(user_input != "quit"):
    user_input = input("choose one: add, search, view, quit")
    if(user_input == "add"):
        name = input("enter your name")
        phone = input("enter your phone number")
        booking[name] = phone
    elif(user_input == "search"):
        name1 = input("Enter a name")
        if(user_input in booking):
            print(booking[name1])
        else:
            print("not found")
    elif(user_input == "view"):
        if len(booking) > 0:
            for key, value in booking.items():
                print(f"{key}: {value}")
               
        else:
            print("not found")
    elif(user_input == "quit"):
        print("good bye")
    
       
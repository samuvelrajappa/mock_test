def menu(choice):
    if choice == 1:
        get_number = int(input("Enter the number: "))
        print("Square of the number is:", get_number ** 2)
    elif choice == 2:
        get_number = int(input("Enter the number: "))
        print("Cube of the number is:", get_number ** 3)
    elif choice == 3:
        get_number = int(input("Enter the number: "))
        if get_number % 5 == 0:
            print("Divisible by 5")
        else:
            print("Not Divisible by 5")
    elif choice == 4:
        return
    else:
        print("Invalid Choice")

choice = 0
while choice != 4:
    print("Enter 1 to check Square of a number")
    print("Enter 2 to check Cube of a Number")
    print("Enter 3 to check Check Divisible by 5 or not")
    print("Enter 4 to exit")
    choice = int(input("Enter your choice: "))
    menu(choice)
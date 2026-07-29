def menu(choice):
    if choice == 1:
        get_number = int(input("Enter the number: "))
        if get_number % 2 == 0:
            print("Even Number")
        else:
            print("Odd Number")
    elif choice == 2:
        get_number = int(input("Enter the number: "))
        if get_number < 0:
            print("Negative Number")
        elif get_number == 0:
            print("Zero")
        else:
            print("Positive Number")
    elif choice == 3:
        get_number = int(input("Enter the number: "))
        if (get_number % 4 == 0 and get_number % 100 != 0) or (get_number % 400 == 0):
            print("Leap Year")
        else:
            print("Not Leap Year")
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
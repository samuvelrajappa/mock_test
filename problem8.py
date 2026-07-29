get_number = int(input("Enter the number: "))
if get_number <= 1:
    print("Not Prime")
else:
    is_prime = True
    for i in range(2, int(get_number ** 0.5) + 1):
        if get_number % i == 0:
            is_prime = False
            break
    if is_prime:
        print("Prime Number")
    else:
        print("Not Prime")
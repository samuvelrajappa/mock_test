get_number1 = int(input("Enter the 3 digit first number: "))
get_number2 = int(input("Enter the 3 digit second number: "))
convert1 = str(get_number1)
convert2 = str(get_number2)
store1 = (int(convert1[0]) + int(convert1[-1]))
store2 = (int(convert2[0]) + int(convert2[-1]))
display = 0
if store1 < store2:
    for i in range(len(convert2)):
        display += int(convert2[i])
    print(convert2, "sum of the array:", display)
else:
    for i in range(len(convert1)):
        display += int(convert1[i])
    print(convert1, "sum of the array:", display)
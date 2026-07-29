get_number = int(input("Enter the number:"))
convert = str(get_number)
display = (int(convert[0]) + int(convert[-1]))
if display <= 10:
    print("Success")
else:
    print("Failure")
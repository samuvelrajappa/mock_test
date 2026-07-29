get_number = int(input("Enter the 4 digit number:"))
convert = str(get_number)
display = 0
for i in range(len(convert)):
    if i == 1 or i == 2:
        display += int(convert[i])
if display >= 10:
    print("Success")
elif int(convert[1]) > 7 or int(convert[2]) > 7:
    print("Success")
else:
    print("Failure")
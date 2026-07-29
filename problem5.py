get_number = int(input("Enter the number:"))
convert = str(get_number)
display = 0
for i in range(len(convert)):
    display += int(convert[i])
if display >= 14:
    print("True")
else:
    print("False")
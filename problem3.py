get_number = int(input("Enter the number:"))
convert1 = str(get_number)
adding = 0
display = 0
for i in range(len(convert1)):
    adding += int(convert1[i])
#print(adding)
if adding >= 10:
    convert2 = str(adding)
    for j in range(len(convert2)):
        display += int(convert2[j])
    print(display)
else:
    print(adding)
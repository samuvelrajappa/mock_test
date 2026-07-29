n = int(input("Enter the size of the Array: "))
arr = []
for i in range(n):
    num = int(input(f"Enter the {i+1} number: "))
    arr.append(num)
target = int(input("Enter the target number: "))
#print(arr)
store = []
for i in range(len(arr)):
    for j in range(i+1, len(arr)):
        if arr[i] + arr[j] == target:
            store = [i, j]
            break
print(store)
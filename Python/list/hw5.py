mylist = []
n = int(input("Enter Number You Want to Append : "))
for i in range(n):
    number = int(input("Enter Number : "))
    mylist.append(number)
print("Data i List : ")
sum = 0
for item in mylist :
    print(item)
    sum += item
    average = sum/n
print("Sum = ",sum)
print("Average = ",average)
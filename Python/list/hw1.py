mylist = []
n = int(input("Enter Number You Want to append : "))
for i in range(n):
    number = int(input("Enter Number : "))
    mylist.append(number)
print("This is Even Numbers : ")
for item in mylist:
    if item % 2 == 0:
        print(item)
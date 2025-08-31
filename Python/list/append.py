mylist = []
n = int(input("Enter Number of data to append : "))
for i in range(n):
    number = int(input("Enter Value Of Number : "))
    mylist.append(number)
print("Data in List")
for item in mylist:
    print(item)
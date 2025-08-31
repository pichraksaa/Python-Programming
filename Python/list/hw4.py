mylist = []
n = int(input("Enter number you want to append : "))
for i in range(n):
    number = int(input("Enter number : "))
    mylist.append(number)
positive_count = 0
negative_count = 0
for num in mylist:
    if num > 0:
        positive_count += 1
    else :
        negative_count += 1
print("-----------------------------------")
print("Positive Number : ",positive_count)
print("Negative Number : ",negative_count)
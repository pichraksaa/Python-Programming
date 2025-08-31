mylist = []
n = int(input("Enter Number You Want to append : "))
for i in range(n):
    number = int(input("Enter Number : "))
    mylist.append(number)
even_count = 0
odd_count = 0
for num in mylist:
    if num % 2 ==0:
        even_count += 1
    else:
        odd_count += 1
print("---------------------------------")
print("Even Numbers : ",even_count )
print("Odd Numbers : ",odd_count)

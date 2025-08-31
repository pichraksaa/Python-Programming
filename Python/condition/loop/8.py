print("Write a program to find sum of all odd numbers : ")
sum = 0
n = int(input("Enter value of n : "))
for number in range(1,n + 1):
    if number % 2 != 0:
        sum += number
print("The value of sum odd number = ",sum)
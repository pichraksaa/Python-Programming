print("Write a program to find sum of all even numbers : ")
n = int(input("Enter Value of n : "))
sum = 0
for number in range(1,n+1):
    if number % 2 == 0:
        sum += number
print("Value of sum even numbers = ",sum)
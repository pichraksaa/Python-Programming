print("Write a program to find sum of enter of enter number from user and find average : ")
count=int(input("Input no of number : "))
sum = 0
for number in range(count):
    num=int(input("enter value of number 1 : "))
    sum += num
    average = int(sum/count)
print("-----------------------------------")
print("Sum = ",sum)
print("average = ",average)
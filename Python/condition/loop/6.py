#print("Write a program to find sum of all natural numbers : ")
#sum = 0
#count= int(input("Enter Number of loop : "))
#for i in range(count):
    #print(i+1)
    #sum=int(sum+(i+1))
#print(sum)

print("Write a program to find sum of all natural numbers : ")
sum = 0
n = int(input("Enter Value of n : "))
for number in range(1,n+1):
    sum += number
print("The Value of sum = ",sum)

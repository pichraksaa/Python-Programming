print("Write a program to print multiplication table of any number : ")
n=int(input("Enter the value of n to display its multiplication table : "))
for i in range(1,11):
    print(f"{n} * {i} = {n * i}")
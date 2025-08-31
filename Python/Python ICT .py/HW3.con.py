num1 = float(input("Enter Number1 : "))
num2 = float(input("Enter Number2 : "))
num3 = float(input("Enter Number3 : "))
if(num1 >= num2 and  num1>=num3):
    print("The largest number = ",num1)
elif(num2 >= num1 and num2 >= num3):
    print("The largest number = ",num2)
else:
    print("The largest number = ",num3)

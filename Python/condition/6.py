print("Find maximum of three number")
number1=int(input("Enter value of number 1 : "))
number2=int(input("Enter value of number 2 : "))
number3=int(input("Enter value of number 3 : "))
print("-----------------------------------------")
# if number1 > number2 and number1 > number3:
#     max=number1
# if number2 > number1 and number2 > number3:
#     max=number2
# else :
#     max=number3

if number1 > number2:
    max1 = number1
    if max1 > number3:
        max = max1
    else:
        max = number3
else:
    max1 = number2
    if max1 > number3:
        max = max1
    else:
        max = number3
print("Maximum = ",max)
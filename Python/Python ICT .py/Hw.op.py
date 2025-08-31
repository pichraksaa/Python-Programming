#Calculator number arthematic (+,-,*,/) result float all

value1 = int(input("Input number1 : "))
value2 = int(input("Input number2 : "))
print(f"Value_1 = {value1} and Value_2 = {value2}")
add = value1 + value2
sub = value1 - value2
multiple = value1 * value2
dev = value1 / value2
# float() function convert all value to float 
print(f"Add: {value1} + {value2} = {float(add)}")
print(f"Sub : {value1} - {value2} = {float(sub)}")
print(f"Multiple : {value1} * {value2} = {float(multiple)}")
print(f"Dev : {value1} / {value2} = {float(dev)}")
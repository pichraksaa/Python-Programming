#no parameter and no return
def java():
    print("Welcome To Java Page !!")
java()

#no parameter and has return
def kotlin():
    return "Here's my Kotlin Project !!"
my_kotlin = kotlin()
print(my_kotlin)

#has parameter and no return
def money(salary):
    print("My salary in a month :",salary)
money(5000)

#has parameter and has return
def total(a,b):
    return a *b
get = total(8,2)
print(f"Total = {get}")
c = 10
value = get - c
print(f"Value = {value}")

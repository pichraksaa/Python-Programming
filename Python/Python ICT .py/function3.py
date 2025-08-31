# Create a function
def display_system():
    print("============= Display system ==============")
def print_name(name,age,gender):
    print(f"My name : {name}\t My Age : {age}\t Gender : {gender}")
def print_name(name,age):
    return f"name :{name} age: {age}"
# called function
display_system()
name = input("Enter name : ")
age = input("Enter age : ")
#called method print_name(name,age,gender)

storedata = print_name(name,age)
print(storedata)

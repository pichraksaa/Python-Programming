#no parameter and no return :
def message_alert():
    print("Python for you !")
message_alert()

#no parameter and has return
def message():
    return "Python for You!! Function Return"
messageAlert= message()
print(messageAlert)

#has parameter and no return
def message_name(name):
    print(f"My name : {name}")
message_name("Raksa")

#has parameter and has return
def message_namereturn(name):
    return name
Raksa = message_namereturn("Raksa")
print("Hello : ",Raksa)
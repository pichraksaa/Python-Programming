#list []
#Tuple ()
#set {}

#How to Declare Set
fruit = {"Apple","Banana","Coconut"}
print(fruit)
fruit2 = list(fruit)
print(fruit2)
bankAccount = {"saving","Payroll","Mobile saving"}
print(bankAccount)
bankAccount.add("Personal")
print("Bank Account add new :",bankAccount)
bankAccount.remove("saving")
print(f"remove account : {bankAccount}")
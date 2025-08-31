name = input("Enter Name : ")
gender = input("Enter Gender :")
age = int(input("Enter Age : "))
print("="*20,"Show data","="*20)
print("Name : ",name)
print("Age :",age)
if(gender == "Female" and age > 17):
    print("Lady First!!")
    print("She can get married!!")
elif(gender =="Male" and age > 17):
    print("He is not female.")
    print("He can get married!!!")
elif(gender == "Female" and age < 18):
    print("She can not get married!!")
elif(gender == "Male" and age < 18) :
    print("He can not get married!!")
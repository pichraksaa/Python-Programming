print("EDC")
name=input("Enter Name                  :")
old_value=int(input("Enter Old Value    :"))
new_value=int(input("Enter New Value    :"))
use=int(new_value-old_value)
if use<=50:
    price=350
if use>50 and use<=100:
    price=400
if use>100 and use<=150:
    price=500
if use>150 and use<=200:
    price=600
if use>200:
    price=700
print("Use = ",use)
print("Price = ",price)

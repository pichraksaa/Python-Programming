print("Write a program to find total,save and payment of product:")
code=int(input("Enter Code      :"))
name=input("Enter Name          :")
qty=int(input("Enter Quantity   :"))
price=float(input("Enter Price  :"))
total=float(price*qty)
if total>500:
    dis=20
if total>400 and total<=500:
    dis=15
if total>300 and total<=400:
    dis=10
if total>200 and total<=300:
    dis=5
if total<=200:
    dis=0
print("Discount",dis)
save=float(total*dis/100)
payment=float(total-save)
print("Total",total)
print("Save",save)
print("Payment",payment)



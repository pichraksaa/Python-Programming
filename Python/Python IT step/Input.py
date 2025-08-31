shop_name=input("Enter Your Shop Name: ")
TAX_RATE=0.1
DISCOUNT = 10.0 #discount = 10%
item_price = float(input("Enter Your Price: "))
item_quantity = int(input("Enter Your Quantity: "))
Total=(item_price+ (item_price*TAX_RATE))*item_quantity
"""member=input("Are you a member?") == "Yes"
print(shop_name)
if member:
    total_dis= Total-(Total*DISCOUNT/100)
    print(total_dis)
else :
    print(Total)"""
member = input("Are You a member?")
# member.lower() == "yes"
# member.upper() =="YES"
#member.capitalize() =="Yes"
if(member.strip().lower( )== "yes") :
    total_dis = Total -(Total*DISCOUNT/100)
    print(total_dis)
else :
    print(Total)




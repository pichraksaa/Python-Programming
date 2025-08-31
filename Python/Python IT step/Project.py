shop_name="ShoesJin"
"""Tax= 10
price = 2.5
quantity = 3
total_price=(price*quantity)+(Tax*price*quantity/100)"""
# tax 10%
Tax=0.1
price = 2.5
quantity=3
total_price=(price+(price*Tax))*quantity
member = True
print("Shop Name :",shop_name)
print("Tax :",Tax)
print("Item price:",price,"$")
print("Item quality:",quantity)
print("Total price =",total_price)
print("Are you a member?",member)

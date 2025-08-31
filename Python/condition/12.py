print("Write a program to find salary of staff")
id=int(input("Enter Id                      :"))
name=input("Enter Name                      :")
gender=input("Enter Gender                  :")
cross_salary=int(input("Enter Cross_salary  :"))
if cross_salary>1250000:
    tax_rate=20
    deduction=70000
if cross_salary>8500000 and cross_salary<=1250000:
    tax_rate=15
    deduction=60000
if cross_salary>2000000 and cross_salary<=8500000:
    tax_rate=10
    deduction=55000
if cross_salary>1500000 and cross_salary<=2000000:
    tax_rate=5
    deduction=45000
if cross_salary<=1500000:
    tax_rate=0
    deduction=0
print("Tax Rate = ",tax_rate)
print("Deduction = ",deduction)
net_salary=int((tax_rate/100*cross_salary)+deduction)
total_salary=int(cross_salary-net_salary)
print("Net Salary = ",net_salary)
print("Total Salary = ",total_salary)
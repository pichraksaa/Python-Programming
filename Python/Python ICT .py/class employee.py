class Employee :
    def __init__(self, emp_id, emp_name, emp_age, emp_city):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.emp_age = emp_age
        self.emp_city = emp_city
    def __str__(self):
        return f"{self.emp_id}\t{self.emp_name}\t{self.emp_age}\t{self.emp_city}"
obj = Employee("1","Visoth","23","Phnom Penh")
print(obj)

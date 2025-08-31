def greeting(name,age):
    print(f"Name : {name}\n Age : {age} years old")
greeting("Raksa",18)
print("=========================")
greeting(18,"Raksa") # No
greeting(age=18,name="Raksa")

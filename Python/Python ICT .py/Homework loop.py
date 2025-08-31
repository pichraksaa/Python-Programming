num = 1
for num in range (1,11):
    print(num)
    
print("="*10,"Loop item from list and show index","="*10)
list = ["Python","Java","C++","Javascript","C#"]
index = 1
for index , item in enumerate(list):
    print(f"{index} : {item}")
namelist = [1,23,2.5,"string"]
print(namelist)
print("Value: ",namelist[1])
namelist.remove(23)
print("Name list removed:",namelist)
namelist.remove("string")
print("namelist removed string : ",namelist)
print("Original Name list:",namelist)

namelist.insert(0,"Apple")
print("After add apple:",namelist)
namelist.append("Orange")
print(namelist)
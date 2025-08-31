"""value1 = True
value2 = False
if(value1):
    print("if working")
else:
    print("if (not working)")"""

"""if(False):
    print("if (working)")
elif(False):
    print("elif working")
else :
    print("else working")"""

peopleAge = int(input("Enter Age of People : ")) # can vote
if(peopleAge > 18):
    print(f"You are {peopleAge} years old so you can vote.")
else:
    print(f"You are {peopleAge} years old so you can not vote.")
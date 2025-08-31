x = ["apple","banana"]
y = ["apple","banana"]
z = x
print(x is z) # returns True because z is the same object as x
print(x is y) # returns False because x is no the same object as y, even if they have the same content
print(x == y) # to demonstrate the difference between "is"

print(x is not y)
print(x is not z) #
print(x != y)
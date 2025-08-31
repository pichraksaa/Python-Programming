test = lambda name : print(name)
test("lambda name")

sum = lambda a,b : a+b
print("Result=",sum(7,3))

checking = lambda a : "Even" if a % 2 == 0 else "odd"
print(checking(3))
NumTuple = (5,6,7,8)
print("Number in Tuple : ",NumTuple)
print("Index Of 7 :",NumTuple.index(7))
print("Count Number 5 :",NumTuple.count(5))
ConTupleToList = list(NumTuple)
print("Convert Tuple to List :",ConTupleToList)
ConTupleToList[0] = 1
ConTupleToList[1] = 2
ConTupleToList[2] = 3
ConTupleToList[3] = 4
print("My list after change:",ConTupleToList)
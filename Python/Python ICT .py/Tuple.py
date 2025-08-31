myTuple = ("Apple","Orange","Banana")
print(myTuple)

#Access by Index
print(myTuple[0])

ConTupleToList = list(myTuple)
print("Convert Tuple to List: ",ConTupleToList)

#Day of weeks
dayOfweek = ("Mon","Tue","Wed","Thu","Fri","Sat","Sun")
print(dayOfweek)
#Tuple Unchange
print("Index of Sunday : ",dayOfweek.index("Sun"))
print("Duplicated day: ",dayOfweek.count("Wed"))
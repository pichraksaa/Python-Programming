number = lambda max, min : max if max > min else min
print(number(5,3))
print(number(3,5))

print("=====================================")

get_min = lambda a,b : min(a,b)
print("Minimum = ",get_min(3,7))
get_max = lambda a,b : max(a,b)
print("Maximum = ",get_max(3,7))
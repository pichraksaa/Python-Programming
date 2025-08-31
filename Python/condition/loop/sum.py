sum = 0
count = int(input("enter number of loop :  "))
for i in range(count):
    print(i+1)
    sum = int(sum + (i+1))
print(sum)

# i = 0, i<5 , true
    #sum = sum + (i+1), sum = 0+0+1=1
# i=1, i<5 , true
    #sum = sum + (i+1), sum= 1+1+1=3
# i=2, i<5 , true
    #sum = sum + (i+1), sum=3+2+1=6
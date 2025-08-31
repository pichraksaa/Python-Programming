rows = 4
cols = 5
num = 1
for i in range(rows):
    for j in range(cols):
        print(f"{num:<3}", end=" ")
        num += 1
    print()
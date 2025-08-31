print("Write a program to find total score,average and grade of student:")
id=int(input("Enter ID      :"))
name=input("Enter Name      :")
score1=int(input("Enter Score1      :"))
score2=int(input("Enter Score2      :"))
score3=int(input("Enter Score3      :"))
total_score=int(score1+score2+score3)
average=float(total_score/3)
print("Total score =     ",total_score)
print("Average =         ",average)
print("Find Grade:  ")
if average>90 and average<=100:
    print("Grade : A")
    print("Description  : Excellent")
if average>80 and average<=90:
    print("Grade : B")
    print("Description  : Very Good")
if average>70 and average<=80:
    print("Grade : C")
    print("Description  : Good")
if average>60 and average<=70:
    print("Grade : D")
    print("Description  : Average")
if average>=50 and average<=60:
    print("Grade : E")
    print("Description  : Pass")
if average<50:
    print("Grade : F")
    print("Description  : Fail")